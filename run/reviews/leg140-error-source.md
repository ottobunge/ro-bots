# LEG-140 ERROR-SOURCE ANALYSIS — the decide-error class is 100% heartbeat-sourced

Reader: `.work/leg140_error_source.py` (window-scoped 19:00-20:30 UTC; per persona, each
decide_response classified by its nearest preceding event within 15 s — chat_heard channel,
world_event kind, else heartbeat/none).

## Result

| source | error decides | share of errors | base share of all decides |
|---|---|---|---|
| heartbeat/none (no event ≤15 s) | **51** | **100.0%** | 8.2% |
| chat:* (held lane) | 0 | 0.0% | — |
| world_event:* (reactive) | 0 | 0.0% | — |

All 4,264 decides, 51 errors. **In-class error rate: 51/350 ≈ 14.5% of heartbeat decides fail,
~0% of every event-triggered decide.**

## Interpretation

- The decide-tick jitter (`0528b423`, public-ChatHeard hold) WORKS for its lane: zero chat-sourced
  errors in the whole window.
- The error class lives entirely in the HEARTBEAT lane (30-75 s cadence), which the jitter
  deliberately does not touch. Error timestamps cluster at the window start (19:01-19:13 — the
  login burst re-syncs every persona's heartbeat phase) and again at 19:57 / 20:08-20:12 — the
  transport-churn rebuilds (29 events) re-sync phases a second time.
- Mechanism: mass login/relogin rebuilds re-arm all heartbeats in the same 30-75 s band, so the
  phases collide (birthday effect at ~0.76 s/request service); the 15.0 s client deadline clips
  the FIFO tail. The chat hold cannot help a lane it does not gate.

## Fix shape (next slice)

Persona-seeded phase offset on the heartbeat timer at agent start AND at transport rebuild
(offset within the existing 30-75 s band, deterministic per persona) so mass rebuilds do not
re-sync the fleet. Chat hold stays as-is. TDD; branch `t3/heartbeat-phase`; leg-141 validates
live (bar: error share <0.5%).
