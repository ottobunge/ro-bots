# LEG-145 VERDICT — picklog activity 3rd consecutive (Wed morning)

Window: Wed 2026-12-02 09:00-10:30 Madrid (08:00-09:30 UTC), all 29 agents.
Schedule [[2,9.0,10.5]] (21ad67bc). Launch 08:50:48, computed dur 6252s,
drain ~10:35, RuntimeMaxSec 6552. Preflight green (DECIDE-OK 0.55s,
backends 200 at 07:20; fleet 6,688 / PM14 1,123z).

## BAR 1 — per-window picklog P>0 AND S>0: PASS (3rd consecutive)

Window-scoped picklog: **19 M (monster-drop rows) / 15 P (pickup rows) /
14 S (sell-item rows)**. Legs 143, 144 and 145 all show pickup and sale
activity during their scheduled windows. Aggregate type counts do not prove
that any particular dropped item was picked up and sold; that stronger claim
requires item/character/time linkage plus received inventory and zeny changes.

## Close-write: PASS — 21st

population-receipt-145-1796197853.json written at close; computed-duration
law held.

## Economy

Fleet 6,688 -> **6,957 (+269)**. zenylog window rows: eight positive
sales / two distinct sellers (concentrated). BOTH-ARM: 3
attackers / 113 attacks; two sellers (floor met narrowly).

## Knife watch: FAIL (5th leg)

PoringMuffin14 (g01m02) 1,123z -> **1,123z**. Purchaser-pooling
remains an Otto decision, but PM14's own lack of a verified sale needs
trace-level diagnosis before calling that decision the only blocker.

## Decide error share: 1.37% (SECONDARY — no bar)

Exact scheduled-window traces contain 3,804 successful responses and 53
errors (3,857 attempts). The original 3,896-attempt denominator was not
reproduced by this window filter; the printed sequence 1.53%, 2.08%, 1.93%,
1.37% is not monotonic. Client-only timeout waves do not establish an internal
server cause; read-only :8091 slot/queue telemetry during a live wave can test
that hypothesis. Any relaunch requires Otto's authorization.

## VERDICT: 2/3

PASS: picklog pickup/sale activity (3rd consecutive scheduled window),
close-write 21st, economy +269. FAIL: knife (no PM14 purchase).

## Sustained-population evidence (roadmap 2)

Legs 104-145: 14 validated windows across 7 days at 29 agents; picklog
pickup/sale activity in three consecutive windows; receipt streak 21
post-fix. The sustained multi-window declaration (roadmap 2) stands.

## Next concrete actions

1. Purchaser-pooling decision (Otto) and PM14 sale-funnel diagnosis before
   asserting the knife/equip path is unblocked.
2. Read-only :8091 inspection during a live timeout wave to test the
   server-side hypothesis; relaunch remains Otto's call.
3. Leg-146 stage at the next planning wake (Wed evening).

## Evidence correction — 2026-12-02

The original 10:51 verdict's aggregate M/P/S rows were described as an
established same-item chain; they establish separate event classes in the
window, not a linked item path. Its "second-best" zeny ranking was also
false against earlier larger gains. Exact-window trace filtering gives
3,857 decide responses, not 3,896, and the cited percentage sequence is
non-monotonic. The predeclared P>0/S>0 bar, 2/3 score, receipt and DB totals
are unchanged. A metadata-wrapped seed passed the fallback loader but failed
the tracked canonical-file test; it was flattened with all balances intact.
