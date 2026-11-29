"""Decide-tick jitter: per-agent chat-admission holds + the admission tap.

run/reviews/decide-error-probe.md verdict (b): the ~1% PlayingBackendError
class is the fixed 15.0 s decide deadline clipping the tail of the server-side
FIFO decide queue during fleet-synchronized decide admissions. The leg-139
trace shows the dominant synchronization source is the PUBLIC chat lane: one
broadcast line reaches every agent on the farm map at the same instant and
each ungated ChatHeard decides immediately (30+ admissions inside one 10 s
bucket, min 27.5). The heartbeat lane already carries the 2026-11-16
anti-phase jitter; this slice jitters the event lane: each agent holds a
public ChatHeard for a deterministic per-persona offset inside a bounded
window before the decide is admitted, so a broadcast's decides trickle into
the queue instead of arriving 29 deep. The deadline stays exactly 15.0 s.
"""

import argparse
import importlib
import inspect
import json
import random
from pathlib import Path
from typing import Any

import pytest

from robots.adapters.decision.stub import ScriptedDecisionModel
from robots.adapters.playing_backends import PlayingDecision, make_private_decision
from robots.app.agent_runtime import HEARTBEAT_MIN_S, AgentHost, ScheduledAgent, load_manifest
from robots.app.brain import EventDrivenBrain, TickResult
from robots.app.decide_jitter import (
    DECIDE_BURST_SPREAD_S,
    DecideAdmissionTap,
    TappedDecision,
    chat_decide_hold_s,
    chat_event_hold_s,
)
from robots.domain.events import ChatHeard, DamageTaken
from robots.domain.model import ChatLine
from robots.playing import build_roster
from robots.popgen import generate_population
from tests.test_agent_host import (
    STUB_ANSWERS,
    FakeClock,
    FakeGameClient,
    _StaticChat,
    make_entry,
    make_roster,
)
from tests.test_popgen import make_spec


@pytest.fixture
def population_files(tmp_path: Path):
    """The minimal manifest+population pair AgentHost needs offline."""

    def write(count: int) -> tuple[Path, Path]:
        population = generate_population(
            make_spec(friend_groups=count // 4, friends_per_group=(4, 4), solo_agents=count % 4)
        )
        manifest = tmp_path / "manifest.json"
        manifest.write_text(json.dumps(population.manifest))
        summary = tmp_path / "population.json"
        summary.write_text(json.dumps(population.summary()))
        return manifest, summary

    return write


# ------------------------------------------------------------------ helpers


class RecordingBrain:
    """Duck-typed brain double: records delivered events with their instant."""

    def __init__(self, clock: FakeClock) -> None:
        self._clock = clock
        self.seen: list[tuple[float, Any]] = []
        self.decision_count = 0

    def start(self, state: Any) -> TickResult:
        return TickResult((), {})

    def step_script(self, state: Any, *, can_resume: bool = True) -> TickResult:
        return TickResult((), {})

    def handle_event(self, state: Any, event: Any, *, trigger: str | None = None) -> TickResult:
        self.seen.append((self._clock.now, event))
        self.decision_count += 1
        return TickResult((), {})


def hold_agent(
    persona_id: str = "Doramir-01",
    *,
    hold_s: float | None = None,
    brain: Any | None = None,
    clock: FakeClock | None = None,
) -> tuple[ScheduledAgent, FakeGameClient, FakeClock]:
    """A connected ScheduledAgent with no heartbeat decides inside the test span."""
    roster = make_roster()
    client = FakeGameClient(make_entry(persona_id))
    clock = clock or FakeClock()
    kwargs: dict[str, Any] = {}
    if hold_s is not None:
        kwargs["chat_decide_hold_s"] = hold_s
    agent = ScheduledAgent(
        roster.personas[persona_id],
        make_entry(persona_id),
        brain=brain or EventDrivenBrain(ScriptedDecisionModel(dict(STUB_ANSWERS)), _StaticChat()),
        client=client,
        tick_clock=clock,
        heartbeat_min_s=10000.0,
        heartbeat_max_s=10001.0,
        rng=random.Random(7),
        threaded=False,
        **kwargs,
    )
    assert agent.connect()
    return agent, client, clock


def say(client: FakeGameClient, text: str = "hello fleet", gid: int = 99999) -> None:
    """Inject one public line into the fake client's chat model."""
    client.chat = [*(getattr(client, "chat", None) or []), (gid, text)]


def public_chat(text: str = "hi") -> ChatHeard:
    return ChatHeard(ChatLine(channel="public", sender="ZenySong", text=text, at=0.0))


# ------------------------------------------------------- deterministic holds


def test_hold_deterministic_per_persona() -> None:
    for pid in ("pop_0003_g00m00", "pop_0069_s01", "Doramir-01"):
        assert chat_decide_hold_s(pid) == chat_decide_hold_s(pid)


def test_standalone_agent_keeps_instant_chat() -> None:
    agent, _, _ = hold_agent("Doramir-01")
    assert agent._chat_decide_hold_s == 0.0


def test_hold_bounds_never_widen_the_cadence_window() -> None:
    for i in range(29):
        hold = chat_decide_hold_s(f"pop_{i:04d}_g00m00")
        assert 0.0 <= hold < DECIDE_BURST_SPREAD_S
    # The hold window never widens the existing decide-cadence envelope: a
    # chat decide is admitted no later than one shortest heartbeat interval.
    assert DECIDE_BURST_SPREAD_S <= HEARTBEAT_MIN_S


def test_holds_spread_across_the_fleet() -> None:
    holds = [chat_decide_hold_s(f"pop_{i:04d}_g00m00") for i in range(29)]
    assert max(holds) - min(holds) >= 0.6 * DECIDE_BURST_SPREAD_S
    assert len({round(h, 6) for h in holds}) >= 20


def test_only_public_chat_is_held() -> None:
    party = ChatHeard(ChatLine(channel="party", sender="a", text="x", at=0.0))
    assert chat_event_hold_s(public_chat(), 5.0) == 5.0
    assert chat_event_hold_s(party, 5.0) == 0.0
    assert chat_event_hold_s(DamageTaken(amount=3), 5.0) == 0.0


# ------------------------------------------------------------ delivery timing


def test_zero_hold_chat_decides_same_tick() -> None:
    brain = RecordingBrain(FakeClock())
    agent, client, _ = hold_agent(hold_s=0.0, brain=brain)
    say(client)
    agent.tick()
    assert brain.decision_count == 1
    assert brain.seen[0][0] == 0.0


def test_held_chat_releases_by_arrival_plus_hold() -> None:
    clock = FakeClock()
    brain = RecordingBrain(clock)
    agent, client, _ = hold_agent(hold_s=5.0, brain=brain, clock=clock)
    say(client, "late line")
    agent.tick()
    assert brain.decision_count == 0  # held at t=0
    clock.now = 4.0
    agent.tick()
    assert brain.decision_count == 0  # still held before release
    clock.now = 6.0
    agent.tick()
    assert brain.decision_count == 1  # released <= arrival + hold + one tick
    assert brain.seen[0][0] == 6.0


def test_fifo_order_preserved_under_hold() -> None:
    clock = FakeClock()
    brain = RecordingBrain(clock)
    agent, client, _ = hold_agent(hold_s=5.0, brain=brain, clock=clock)
    say(client, "first")
    agent.tick()
    clock.now = 4.0
    say(client, "second")
    agent.tick()
    clock.now = 10.0
    agent.tick()
    texts = [e.line.text for _, e in brain.seen]
    assert texts == ["first", "second"]


def test_two_agents_admit_the_same_chat_at_different_instants() -> None:
    holds = {pid: chat_decide_hold_s(pid) for pid in make_roster().personas}
    ordered = sorted(holds, key=lambda p: holds[p])
    pid_a, pid_b = ordered[0], ordered[-1]
    assert holds[pid_a] != holds[pid_b]

    brain_a = RecordingBrain(FakeClock())
    brain_b = RecordingBrain(FakeClock())
    agent_a, client_a, clock_a = hold_agent(pid_a, hold_s=holds[pid_a], brain=brain_a)
    agent_b, client_b, clock_b = hold_agent(pid_b, hold_s=holds[pid_b], brain=brain_b)
    say(client_a, "one broadcast")
    say(client_b, "one broadcast")

    decided_at: dict[str, float | None] = {pid_a: None, pid_b: None}

    def note(pid: str, brain: RecordingBrain, now: float) -> None:
        if decided_at[pid] is None and brain.decision_count > 0:
            decided_at[pid] = now

    step = 0.0
    while step <= DECIDE_BURST_SPREAD_S + 2.0:
        note(pid_a, brain_a, clock_a.now)
        note(pid_b, brain_b, clock_b.now)
        step += 0.5
        clock_a.now = step
        clock_b.now = step
        agent_a.tick()
        agent_b.tick()
        note(pid_a, brain_a, clock_a.now)
        note(pid_b, brain_b, clock_b.now)

    assert None not in decided_at.values()
    assert decided_at[pid_a] != decided_at[pid_b]


# --------------------------------------------------------------- admission tap


def test_tap_histogram_counts_per_second() -> None:
    tap = DecideAdmissionTap()
    inner = ScriptedDecisionModel(dict(STUB_ANSWERS))
    model = TappedDecision(inner, tap)
    assert isinstance(model, PlayingDecision)  # the isinstance contract the wiring relies on
    model.decide({})
    model.decide({})
    histogram = tap.histogram()
    assert sum(histogram.values()) == 2
    assert next(iter(histogram.values())) == 2


def test_tap_drain_returns_and_clears() -> None:
    tap = DecideAdmissionTap()
    tap.record(100.0)
    tap.record(100.5)
    assert tap.drain_histogram() == {100: 2}
    assert tap.histogram() == {}


def test_host_admissions_tap_counts_connected_decides(population_files) -> None:
    manifest, population = population_files(3)
    args = argparse.Namespace(solo=True, seed=0, schedule_file=None, playground=False)
    host = AgentHost(
        build_roster(load_manifest(manifest), args),
        manifest,
        population_file=population,
        rng=random.Random(0),
        chat_generator=_StaticChat(),
        client_factory=FakeGameClient,
        run_worldfeed=False,
        heartbeat_min_s=30.0,
        heartbeat_max_s=75.0,
        max_agents=3,
    )
    tap = DecideAdmissionTap()
    host.decide_admissions = tap
    for persona_id, agent in host.agents.items():
        assert agent._chat_decide_hold_s == chat_decide_hold_s(persona_id)
    for agent in host.agents.values():
        clock = FakeClock()
        agent._tick_clock = clock
        agent._threaded = False
        brain = agent.brain
        assert isinstance(brain, EventDrivenBrain)
        brain._model = TappedDecision(brain._model, tap)
        assert agent.connect()
    admissions = sum(host.decide_admissions.histogram().values())
    assert admissions == len(host.agents)


def test_receipt_sample_carries_burst_histogram() -> None:
    # Runtime import only: scripts/ is runner tooling outside the mypy
    # build (files = src, tests), and the repo's tests never import it
    # statically (test_playing_backends uses the same importlib pattern).
    runner = importlib.import_module("scripts.population_host_runner")
    tap = DecideAdmissionTap()
    tap.record(50.0)
    tap.record(50.5)
    host = type("Host", (), {"agents": {}, "decide_admissions": tap})()
    row = runner._sample(host, Path("/tmp"), 0.0, 60.0, set(), "t")
    assert row["decide_admissions_per_s"] == {"50": 2}
    assert tap.histogram() == {}  # drained into the sample


# ------------------------------------------------------- the deadline stays put


def test_decide_deadline_is_unchanged() -> None:
    timeout = inspect.signature(make_private_decision).parameters["timeout"]
    assert timeout.default == 15.0


# ----------------------------------------------------------------- fail closed


def test_hold_rejects_non_finite_spread() -> None:
    with pytest.raises(ValueError, match="positive"):
        chat_decide_hold_s("Doramir-01", spread_s=float("nan"))
    with pytest.raises(ValueError, match="positive"):
        chat_decide_hold_s("Doramir-01", spread_s=-1.0)
