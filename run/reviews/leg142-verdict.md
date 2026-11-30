# LEG-142 VERDICT — clean stagger test (warm backend)

Window: Mon 2026-11-30 20:00-21:30 Madrid (19:00-20:30 UTC), all 29 agents.
Schedule `[[0,20.0,21.5]]` (f9208e78). Launch 19:44:02, computed duration
6658s (drain 21:35), RuntimeMaxSec 6958. Preflight green (DECIDE-OK 0.53s,
:8092 200). Backend warm since 07:47 (post-reboot restore ffa0742f).

## BAR 1 — decide error share <0.5% whole-window: FAIL (1.53%)

Whole window: 4,041 decides / 62 errors = **1.53%** (vs bar 0.5%).
Mid-window bands: burst 1.89% -> min 13-30 1.90% -> min 30-41 0.00%.
Comparison: leg-141 whole-window 1.31% (cold-backend confound, burst 6.48%,
decay to 0.70%/0.18%); leg-140 (pre-stagger, warm) 1.20%.

## THE STAGGER IS NOT VALIDATED — AND THE ERROR CLASS IS RECLASSIFIED

The heartbeat phase stagger (53aa3b2d) moved nothing: warm whole-window
1.53% vs pre-stagger warm 1.20%. Three decisive readings on leg-142's own
traces:

1. **100% of the 62 errors are still heartbeat-sourced** (no chat_heard /
   world_event within 15 s before any error) — same as leg-140.
2. **Six intact bursts, not a burst-then-decay shape**: 5-min buckets
   min 0-5: 12, 20-25: 7, 25-30: 8, 50-55: 10, 55-60: 11, 75-80: 14;
   ZERO errors between bursts. A phase-collision class would smear under
   the stagger and concentrate at login; this persists deep into the warm
   steady phase (14 errors at min 75-80).
3. Arrivals were already shaped (jitter 0528b423, stagger 53aa3b2d) and
   the share is unchanged across three legs of shaping.

This matches the stall-wave class in wiki/reference: short windows during
which the server's decide path wedges — a wave of requests times out
together, then clears; load-insensitive and not fixable by client-side
arrival shaping. **LAW: stop client-side shaping slices. Named-next for
the decide lane is server-side (Otto's call): :8091 slot/queue inspection
during a live window** — consistent with the known slot facts (n_ctx 4096
vs the 8,192 record; zero prompt-cache hits -> cold prefill every request,
~0.76s service at 4 slots; a 15s deadline clips a wedged window's tail).

## Economy

Fleet zeny 6,103 -> **6,307 (+204)**. zenylog window rows: 16 sells / 10
distinct sellers. BOTH-ARM: 20 attackers (190 attacks) / 10 sellers —
floor (>=10 sell) met exactly. Combat thin: 11 killers, 76 base / 49 job
exp (~5 kill-equivalents) — the merchant-conversion-vs-combat tension
continues (named-unsliced, leg-140).

## Knife watch: FAIL (unchanged)

PoringMuffin14 (g01m02) 1,123z -> **1,123z** (0 change; 127 short of the
1,250z item 1204). PM14 authored no sell this window and remains in the
purchaser-authoring gap (purchaser-pooling still awaiting Otto).

## Close-write: PASS — 18th consecutive-with-fix receipt

population-receipt-142-1796064247.json written at window close; the
computed-duration law held (launch 19:44:02 -> drain 21:35, unit
RuntimeMaxSec never fired early).

## VERDICT: 1/4

PASS: close-write 18th. FAIL: stagger bar (1.53% > 0.5%), knife (unchanged),
and the reclassification removes client-side shaping from the fix space
(named-next: server-side inspection, Otto's call). Secondary PASS: BOTH-ARM
floor (20atk/10sell), economy +204.

## Next concrete actions

1. Server-side decide inspection during a live window (Otto's call;
   hard rule: :8091/:8092 are shared, read-only HTTP probes fine).
2. Seed rebased to 6,307 (29 chars, flat persona-keyed).
3. Carrier lane unchanged: prt_in-release leg (reset xXLunasongXx first),
   e2e picklog arming, WoE arc, dashboard control, benchmarks.
