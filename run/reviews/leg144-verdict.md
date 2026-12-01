# LEG-144 VERDICT — economy sustaining (Tue evening)

Window: Tue 2026-12-01 20:00-21:30 Madrid (19:00-20:30 UTC), all 29 agents.
Schedule [[1,20.0,21.5]] (e348db4f). Launch 19:17:58 (early per the
launch-now law; the wake arrived ahead of the band), computed dur 8222s,
drain ~21:32, RuntimeMaxSec 8522. Preflight green (DECIDE-OK 0.50s,
backends 200 at 17:47; fleet 6,565 / PM14 1,123z).

## BAR 1 — per-window picklog P>0 AND S>0: PASS (2nd consecutive)

Window-scoped picklog: **28 M (monster-drop rows) / 18 P (pickup rows) /
16 S (sell-item rows)**. Legs 143+144 both show pickup and sale activity
in the scheduled window. Aggregate type counts do not identify one item
through drop, pickup and sale; that linkage requires item/character/time
correlation with received inventory and zeny changes.

## Close-write: PASS — 20th

population-receipt-144-1796149082.json written at close; the
computed-duration law held again (launch-time-anchored, drain never cut).

## Economy

Fleet 6,565 -> **6,688 (+123)**. zenylog window rows: 11 sells / 7 distinct
sellers. BOTH-ARM: 8 attackers / 170 attacks; 7 sellers (floor met).

## Knife watch: FAIL (4th leg)

PoringMuffin14 (g01m02) 1,123z -> **1,123z** — no verified sale
for PM14 (127 short of the 1,250z item 1204). Purchaser-pooling is
an open Otto decision; the same-agent sale funnel needs its own
trace-level diagnosis before calling pooling the sole blocker.

## Decide error share: 1.93% (SECONDARY — no bar)

4,517 decides / 87 errors. Responses appear in waves, but the
client-only traces cannot assign their internal cause to the shared server.
Read-only slot/queue telemetry during a live wave would test that hypothesis;
any relaunch requires Otto's authorization.

## VERDICT: 2/3

PASS: picklog pickup/sale activity (2nd consecutive window), close-write 20th,
economy +123. FAIL: knife (purchaser-pooling remains an open decision).

## Sustained-population evidence (roadmap 2)

Legs 104-144: 13 validated windows across 6 days at 29 agents (legs 104,
110-114, 120-144 chain), receipt streak 19th+20th post-fix, picklog
pickup/sale activity in two consecutive windows. The sustained multi-window
declaration stands.

## Next concrete actions

1. Purchaser-pooling decision (Otto) and PM14 sale-funnel diagnosis before
   asserting the knife/equip path is unblocked.
2. Server-side :8091 inspection during a live window (Otto's call).
3. Leg-145 stage at the next planning wake.

## Evidence correction — 2026-12-01

The original 21:49 verdict called the two aggregate M/P/S windows a repeating
same-item chain and the decide waves server-caused. The predeclared P>0/S>0
bar and 2/3 score remain unchanged, but those stronger causal/linkage claims
are not established by type counts and client-side timeouts. A same-item
chain requires item/character/time correlation; server attribution requires
slot/queue telemetry during a live wave. No receipt or DB total changed.
