# LEG-143 VERDICT — picklog activity confirmed (Tue morning)

Window: Tue 2026-12-01 09:00-10:30 Madrid (08:00-09:30 UTC), all 29 agents.
Schedule [[1,9.0,10.5]] (2e2435f3). Launch 08:46:07, computed dur 6533s,
drain 10:35, RuntimeMaxSec 6833. Preflight green (DECIDE-OK 0.54s, both
backends 200 at 08:16).

## BAR 1 — per-window picklog P>0 AND S>0: PASS (activity)

Window-scoped picklog: **22 M (monster-drop rows) / 20 P (pickup rows) /
18 S (sell-item rows)**. This closes the old blind spot that picklog was
unavailable: pickups and sales were logged during the same scheduled window.
These aggregate counts do not link an individual dropped item to its pickup
and sale. A same-item chain requires item ID, character ID and time correlation
with received inventory and zeny changes; M rows alone do not count kills.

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

4,378 decides / 91 errors. The responses cluster in waves, but client-only
traces do not locate the stall inside the shared server: request-time source
classification includes public chat and other world events, while response-time
classification can miss their triggers after the ~15s timeout. Read-only
:8091 slot/queue telemetry during a slow window can test the server hypothesis;
any relaunch requires Otto's authorization.

## Anomaly noted (not a bar): trace exp ledger NEGATIVE job delta

The swing_observation exp ledger read base +15 / job -191 — impossible as
a kill measurement (job exp cannot decrease). The scanner likely caught a
malformed or out-of-window snapshot; picklog M=22 is evidence of logged
monster drops, not actor-attributed kills or XP. The exp-ledger tool needs
a sanity gate (deltas < 0 must be dropped per persona, not mixed fleet-wide) —
named, unsliced.

## VERDICT: 3/4

PASS: predeclared picklog activity (P=20/S=18, not a linked item chain),
close-write 19th, economy +258.
FAIL: knife (PM14 stalled on purchaser-pooling, Otto's call).

## Next concrete actions

1. Purchaser-pooling decision (Otto) unblocks the knife/equip arc.
2. Server-side :8091 inspection during a live window (Otto's call).
3. Leg-144 stage at the next planning wake (sustained multi-window
   evidence keeps accumulating: legs 104-143).

## Evidence correction — 2026-12-01

The original 10:47 verdict called the aggregate M/P/S counts a decisive
same-item chain and M rows kill evidence; neither follows from type counts.
The predeclared P>0/S>0 bar and 3/4 score are unchanged. The original
server-only attribution likewise exceeded client-only evidence. These
interpretation corrections do not change the receipt, DB totals, or window
coverage; item-linked transaction proof and server-side request/slot
correlation remain separate work.
