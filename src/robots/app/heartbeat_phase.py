"""Persona-seeded heartbeat phase offset (leg-140 error-source slice).

run/reviews/leg140-error-source.md pinned the leg-140 decide-error class as
100% heartbeat-lane: a mass login or a wave of transport rebuilds re-arms the
whole fleet's heartbeat timers inside the same 30-75 s band and the decides
collide at the shared FIFO queue until the fixed 15.0 s client decide
deadline clips the tail. The offset below is the fix shape: every agent's
heartbeat timer phases its FIRST beat after a (re)start - agent start and
transport rebuild both re-enter through ``ScheduledAgent._start_heartbeat`` -
at a deterministic per-persona offset inside the configured band, so a mass
rebuild de-correlates the fleet instead of re-arming it together.

Laws of this slice:
- The offset is deterministic per persona id (same agent -> same offset
  across restarts, reconnects and transport rebuilds; the seed derives from
  the persona id alone, like ``decide_jitter.chat_decide_hold_s``).
- The offset stays inside the configured [min_s, max_s] band: the periodic
  cadence envelope is never widened (``RandomTimer`` refuses it anyway).
- The chat hold lane is untouched: this module shares no state with
  ``decide_jitter``; the two seeds share only the discipline.
- An explicitly injected phase (the host's stratified fleet spread, a3116ae9)
  wins: a host that already spread its population keeps its arrangement.
"""

import math
import random

#: The persona seed prefix: one deterministic draw per persona id, the same
#: discipline as decide_jitter's "decide-jitter:" prefix.
SEED_PREFIX = "heartbeat-phase:"


def phase_fraction(persona_id: str) -> float:
    """The persona's phase fraction in [0.0, 1.0): one draw per persona id."""
    if not isinstance(persona_id, str) or not persona_id:
        message = "persona_id must be a non-empty string"
        raise ValueError(message)
    return random.Random(SEED_PREFIX + persona_id).random()


def heartbeat_phase_offset_s(persona_id: str, min_s: float, max_s: float) -> float:
    """The persona's first-heartbeat offset after a (re)start, in [min_s, max_s].

    Deterministic per persona id: different personas spread across the band
    instead of sharing one re-arm instant, so two agents rebuilt at the same
    instant get different next-heartbeat offsets.
    """
    for name, value in (("min_s", min_s), ("max_s", max_s)):
        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not math.isfinite(value)
        ):
            message = f"{name} must be a plain finite number of seconds"
            raise ValueError(message)
    if min_s <= 0 or max_s < min_s:
        message = "the heartbeat band must satisfy 0 < min_s <= max_s"
        raise ValueError(message)
    return min_s + phase_fraction(persona_id) * (max_s - min_s)
