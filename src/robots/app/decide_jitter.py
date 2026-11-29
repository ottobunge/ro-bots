"""Client-side decide-tick jitter (decide-error-probe verdict (b)).

The probe (run/reviews/decide-error-probe.md) named the ~1% PlayingBackendError
class as the fixed 15.0 s client decide deadline clipping the tail of the
server-side FIFO decide queue during fleet-synchronized decide admissions.
The leg-139 trace pinned the dominant synchronization source: one PUBLIC chat
broadcast reaches every agent on the farm map in the same instant and every
ungated ChatHeard decides immediately (30+ admissions inside one 10 s bucket).
The heartbeat lane already carries the 2026-11-16 anti-phase jitter
(agent_runtime _heartbeat_phase + persona-seeded uniform re-arm), so this
module jitters the EVENT lane instead: each agent holds a public ChatHeard for
a deterministic per-persona offset inside a bounded window before its decide
is admitted. A 29-deep broadcast burst then arrives spread over the window,
and with the measured ~0.76 s/request service time the queue tail stays under
the 15 s deadline instead of extrapolating to ~22 s.

Laws of this slice:
- The 15.0 s decide deadline is untouched (pinned by a test).
- Holds apply to public chat only: combat/damage/item/NPC events stay
  reactive, and the party reply loop is not delayed.
- The offset is deterministic per persona (same agent -> same offset every
  session), so the de-synchronization is reproducible and testable.
- Holds never lengthen the periodic decide cadence: the heartbeat timers are
  untouched and the spread is bounded by one shortest heartbeat interval.
"""

import math
import random
import threading
import time
from collections import Counter
from typing import Any

from robots.adapters.playing_backends import PlayingDecision

#: Admission spread for a fleet-wide public-chat broadcast burst. Queue math
#: against the probe's measured service time (~0.76 s/request, leg-139 live
#: probe): 29 admissions spread over this window cap the queue depth around
#: 13, whose drain tail (~10 s) stays under the 15 s deadline.
DECIDE_BURST_SPREAD_S = 12.0

_SEED_PREFIX = "decide-jitter:"


def chat_decide_hold_s(persona_id: str, *, spread_s: float = DECIDE_BURST_SPREAD_S) -> float:
    """Deterministic per-persona chat-admission hold in [0, spread_s).

    Same persona -> same offset across restarts, reconnects and runner seeds
    (the seed derives from the persona id alone, like the heartbeat phase).
    Different personas spread across the window instead of sharing one
    admission instant.
    """
    message = "spread_s must be a plain number of seconds"
    if isinstance(spread_s, bool) or not isinstance(spread_s, (int, float)):
        raise ValueError(message)
    if not math.isfinite(spread_s) or spread_s <= 0:
        message = "spread_s must be positive and finite"
        raise ValueError(message)
    return spread_s * random.Random(_SEED_PREFIX + persona_id).random()


def chat_event_hold_s(event: Any, hold_s: float) -> float:
    """The hold this event earns: public chat only; everything else is now."""
    if hold_s <= 0.0:
        return 0.0
    channel = getattr(getattr(event, "line", None), "channel", None)
    return hold_s if channel == "public" else 0.0


class DecideAdmissionTap:
    """Fleet-wide decide-admission recorder: a per-second histogram.

    The population receipt drains it once per sample (30 s), so the samples
    together are the per-second admission timeline the next leg readout uses
    to show the de-synchronization. Thread-safe: decide calls run on each
    agent's own loop thread.
    """

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._buckets: Counter[int] = Counter()

    def record(self, now: float) -> None:
        with self._lock:
            self._buckets[int(now)] += 1

    def histogram(self) -> dict[int, int]:
        with self._lock:
            return dict(self._buckets)

    def drain_histogram(self) -> dict[int, int]:
        """Return the admissions since the previous drain and clear them."""
        with self._lock:
            drained = dict(self._buckets)
            self._buckets.clear()
            return drained


class TappedDecision(PlayingDecision):
    """A PlayingDecision that counts every real admission into a tap.

    A deliberate subclass, not a wrapper: the factory-product isinstance
    contracts (tests and provider wiring) stay true, and the deadline
    wiring inside playing_backends is untouched -- the wrapped inner
    PlayingDecision owns the endpoint and its exact 15.0 s stall bound.
    """

    def __init__(self, inner: Any, tap: DecideAdmissionTap) -> None:
        # Intentionally no super().__init__: the wrapped inner owns the
        # endpoint tuple; the subclassing is only the isinstance contract.
        self._inner = inner
        self._tap = tap

    def decide(self, request: dict[str, Any]) -> dict[str, Any]:
        self._tap.record(time.monotonic())
        response: dict[str, Any] = self._inner.decide(request)
        return response

    def __getattr__(self, name: str) -> Any:
        # Only reached for attributes the subclass itself lacks: forward
        # any PlayingDecision surface the inner instance carries.
        return getattr(self._inner, name)
