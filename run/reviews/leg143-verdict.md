# LEG-143 VERDICT — picklog chain DECISIVE (Tue morning)

Window: Tue 2026-12-01 09:00-10:30 Madrid (08:00-09:30 UTC), all 29 agents.
Schedule [[1,9.0,10.5]] (2e2435f3). Launch 08:46:07, computed dur 6533s,
drain 10:35, RuntimeMaxSec 6833. Preflight green (DECIDE-OK 0.54s, both
backends 200 at 08:16).

## BAR 1 — per-window picklog chain P>0 AND S>0: PASS (decisive)

Window-scoped picklog: **22 M (monster drops) / 20 P (pickups) / 18 S
(sells)**. The drop->pickup->sell chain has per-window ground truth for the
first time (the leg-37-era "picklog cannot arbitrate" state is closed; the
e2e picklog was already armed and live since before leg-142).

## Close-write: PASS — 19th

population-receipt-143-1796111171.json written at close; computed-duration
law held (drain 10:35, unit never fired early).

## Economy

Fleet 6,307 -> **6,565 (+258)**. zenylog window rows: 12 sells / 9 distinct
sellers (picklog S=18 rows counts item rows, zenylog counts transactions —
both healthy). BOTH-ARM: 19 attackers / 91 attacks; 9 sellers (>= the
floor).

## Knife watch: FAIL (unchanged third leg)

PoringMuffin14 (g01m02) 1,123z -> **1,123z** — zero sells authored for PM14
three legs running (127 short of the 1,250z item 1204). The
purchaser-authoring gap (purchaser-pooling) remains AWAITING OTTO; PM14 is
not converting and the knife arc is stalled on that decision.

## Decide error share: 2.08% (SECONDARY — no bar)

4,378 decides / 91 errors. The lane is reclassified server-side stall-wave
(leg-142 verdict f4125f15); client-side shaping is CLOSED by law. No
mid-window action taken. Awaiting Otto's :8091 slot/queue inspection call.

## Anomaly noted (not a bar): trace exp ledger NEGATIVE job delta

The swing_observation exp ledger read base +15 / job -191 — impossible as
a kill measurement (job exp cannot decrease). The scanner likely caught a
malformed or out-of-window snapshot; the picklog M=22 is the authoritative
kill evidence. The exp-ledger tool needs a sanity gate (deltas < 0 must be
dropped per persona, not mixed fleet-wide) — named, unsliced.

## VERDICT: 3/4

PASS: picklog chain (P=20/S=18 decisive), close-write 19th, economy +258.
FAIL: knife (PM14 stalled on purchaser-pooling, Otto's call).

## Next concrete actions

1. Purchaser-pooling decision (Otto) unblocks the knife/equip arc.
2. Server-side :8091 inspection during a live window (Otto's call).
3. Leg-144 stage at the next planning wake (sustained multi-window
   evidence keeps accumulating: legs 104-143).
