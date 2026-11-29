"""Persona-seeded heartbeat phase offset at (re)start (leg-140 error-source slice).

run/reviews/leg140-error-source.md: all 51 leg-140 decide errors fired on the
heartbeat lane (no event within 15 s before the decide; in-class rate 14.5%),
clustered at the window-start mass login and again after the 29 transport
rebuilds - a mass (re)arm re-syncs the fleet's heartbeat phases and the
decides collide at the shared FIFO queue until the fixed 15.0 s client decide
deadline clips the tail. This slice pins the law the fix shape names: each
agent's heartbeat timer carries a deterministic per-persona phase offset
inside the configured band AT AGENT START and AT TRANSPORT REBUILD (the same
seed discipline as decide_jitter.py), so a mass rebuild de-correlates the
fleet instead of re-arming it together. The chat hold lane must remain
untouched (its own slice, 0528b423, is pinned here byte-for-byte).
"""

import random
from types import SimpleNamespace
from typing import Any

import pytest

from robots.app.agent_runtime import ScheduledAgent
from robots.app.decide_jitter import DECIDE_BURST_SPREAD_S, chat_decide_hold_s, chat_event_hold_s
from robots.app.heartbeat_phase import heartbeat_phase_offset_s, phase_fraction
from tests.test_agent_host import FakeClock, FakeGameClient, make_entry, make_roster

BAND = (30.0, 75.0)


def roster_personas() -> list[str]:
    return sorted(make_roster().personas)


def build_agent(persona_id: str, now: float) -> tuple[ScheduledAgent, FakeClock]:
    """A standalone offline agent (no host) with the leg's 30-75 s heartbeat band."""
    roster = make_roster()
    agent = ScheduledAgent(
        roster.personas[persona_id],
        make_entry(persona_id),
        client_factory=FakeGameClient,
        threaded=False,
        heartbeat_min_s=BAND[0],
        heartbeat_max_s=BAND[1],
    )
    clock = FakeClock()
    clock.now = now
    agent._tick_clock = clock
    agent.brain = None
    return agent, clock


def connect(agent: ScheduledAgent) -> None:
    assert agent.connect()


def rebuild(agent: ScheduledAgent) -> None:
    """The live transport-rebuild path: prepare_transport_rebuild + connect."""
    agent.prepare_transport_rebuild(RuntimeError("rx died"))
    connect(agent)


def next_heartbeat_delay_s(agent: ScheduledAgent, clock: FakeClock) -> float:
    """The agent's next-heartbeat offset from now, through the real timer."""
    assert agent.timers is not None
    timer = agent.timers._periodic["idle_review"]
    return timer.fire_at - clock.now


# ------------------------------------------------------- the persona-seed law


def test_offset_is_deterministic_per_persona_id() -> None:
    """Same persona -> same offset on every call; the host, clock and roster
    composition are not inputs (the seed derives from the persona id alone)."""
    for persona_id in roster_personas():
        first = heartbeat_phase_offset_s(persona_id, *BAND)
        assert heartbeat_phase_offset_s(persona_id, *BAND) == pytest.approx(first)
        # The band rescales the same persona fraction.
        assert heartbeat_phase_offset_s(persona_id, 300.0, 1200.0) == pytest.approx(
            300.0 + phase_fraction(persona_id) * 900.0
        )


def test_fleet_personas_get_different_offsets() -> None:
    """Two personas (re)started at the same instant never share one phase."""
    offsets = [heartbeat_phase_offset_s(pid, *BAND) for pid in roster_personas()]
    assert len(set(offsets)) == len(offsets)


def test_offset_lies_inside_the_configured_band() -> None:
    """min <= offset <= max for every persona; the fraction is the seed draw."""
    for min_s, max_s in (BAND, (2.0, 3.0), (300.0, 1200.0)):
        for persona_id in roster_personas():
            offset = heartbeat_phase_offset_s(persona_id, min_s, max_s)
            assert min_s <= offset <= max_s
            assert offset == pytest.approx(min_s + phase_fraction(persona_id) * (max_s - min_s))


def test_offset_rejects_an_empty_persona_id() -> None:
    with pytest.raises(ValueError, match="persona"):
        phase_fraction("")


@pytest.mark.parametrize(
    ("min_s", "max_s"),
    [
        (True, 75.0),
        (30.0, False),
        (float("nan"), 75.0),
        (30.0, float("inf")),
        (0.0, 75.0),
        (75.0, 30.0),
        (-1.0, 30.0),
    ],
)
def test_offset_rejects_invalid_bands(min_s: Any, max_s: Any) -> None:
    with pytest.raises(ValueError, match=r"seconds|band"):
        heartbeat_phase_offset_s("Doramir-01", min_s, max_s)


# ------------------------------------------- agent start + transport rebuild


def test_two_agents_rebuilt_at_the_same_instant_get_different_offsets() -> None:
    """The leg-140 failure mode: a mass rebuild at one instant must NOT re-arm
    the fleet onto one phase - each persona's next heartbeat carries its own
    deterministic offset inside the band."""
    left_id, right_id = roster_personas()[:2]
    left, left_clock = build_agent(left_id, now=0.0)
    right, right_clock = build_agent(right_id, now=0.0)
    connect(left)
    connect(right)
    # The mass rebuild: both agents' transports die and rebuild together.
    left_clock.now = right_clock.now = 500.0
    rebuild(left)
    rebuild(right)
    left_delay = next_heartbeat_delay_s(left, left_clock)
    right_delay = next_heartbeat_delay_s(right, right_clock)
    assert left_delay != right_delay
    assert left_delay == pytest.approx(heartbeat_phase_offset_s(left_id, *BAND))
    assert right_delay == pytest.approx(heartbeat_phase_offset_s(right_id, *BAND))


def test_transport_rebuild_restores_the_persona_offset() -> None:
    """Rebuilds are deterministic per persona: the next-heartbeat offset after
    a rebuild equals the offset after the first start (and after every later
    rebuild), never a bare uniform re-arm."""
    persona_id = roster_personas()[0]
    agent, clock = build_agent(persona_id, now=0.0)
    connect(agent)
    started = next_heartbeat_delay_s(agent, clock)
    expected = heartbeat_phase_offset_s(persona_id, *BAND)
    assert started == pytest.approx(expected)
    clock.now = 500.0
    rebuild(agent)
    assert next_heartbeat_delay_s(agent, clock) == pytest.approx(expected)
    clock.now = 900.0
    rebuild(agent)
    assert next_heartbeat_delay_s(agent, clock) == pytest.approx(expected)


# ------------------------------------------------- the chat lane is untouched


def test_chat_jitter_lane_is_unmodified() -> None:
    """The heartbeat slice shares nothing with the chat hold lane: its spread,
    seed and public-only classification stay byte-for-byte the decide-jitter
    slice's laws (0528b423)."""
    assert DECIDE_BURST_SPREAD_S == 12.0
    for persona_id in roster_personas():
        expected = 12.0 * random.Random("decide-jitter:" + persona_id).random()
        assert chat_decide_hold_s(persona_id) == pytest.approx(expected)
    public = SimpleNamespace(line=SimpleNamespace(channel="public"))
    party = SimpleNamespace(line=SimpleNamespace(channel="party"))
    combat = SimpleNamespace(line=SimpleNamespace(channel=None))
    assert chat_event_hold_s(public, 7.0) == 7.0
    assert chat_event_hold_s(party, 7.0) == 0.0
    assert chat_event_hold_s(combat, 7.0) == 0.0
    assert chat_event_hold_s(public, 0.0) == 0.0
