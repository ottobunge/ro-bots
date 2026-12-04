# LEG-150 VERDICT — picklog activity 8th consecutive; loot rows repeat; fleet +278 (Fri evening)

Window: Fri 2026-12-04 20:00-21:30 Madrid (19:00-20:30 UTC), all 29 agents.
Schedule [[4,20.0,21.5]] persona-keyed (1e0f6b0d). Launch 19:31:23 (early,
launch-now law; window opened 20:00, no head lost), computed dur 7417s,
RuntimeMaxSec 7717. Preflight green (DECIDE-OK; 8091/8092 200; fleet
7,672 / PM14 1,123z). Mid-windows: 13/29 at open (login ramp), **29/29
online at 20:31**, 1,660 decisions by then.

## BAR 1 — per-window picklog activity P>0 AND S>0: PASS (8th consecutive)

Window-scoped picklog: **22 M / 19 P / 20 S / 11 L**. The **11 loot (L)
rows repeat leg-149's first-ever 4** — the drop->pickup hop now has
server-side evidence in two consecutive windows. Aggregate type counts
remain activity, not a same-item chain (claim-bounding per 7d5e49fa);
leg-138 (47M/42P/38S) remains the era-wide ceiling.

## Close-write: PASS — 26th

population-receipt-150-1796409089.json self-written at close (runner
inactive after drain); computed-duration law held.

## Economy

Fleet 7,672 -> **7,950 (+278)** — eighth consecutive fleet-positive
window, the second-largest delta within legs 143-150 (leg-145 +269;
leg-136's +645 remains the era record). zenylog: 17 positive sale rows /
**11 distinct sellers** (new high within legs 143-150). BOTH-ARM:
**18 attackers / 156 attacks**; 11 sellers.

## Knife watch: FAIL (10th leg)

PoringMuffin14 (g01m02) 1,123z -> 1,123z. purchaser-pooling remains
AWAITING OTTO.

## Decide error share: 1.75% (SECONDARY — no bar)

4,465 decides / 78 errors — back inside the 1-2% band (leg-149's 2.50%
login-wave confound not repeated at this magnitude; 29 TRANSPORT DOWN
again at the window-open wave, one per agent, all recovered, no flapping).
Lane remains server-side stall-wave (leg-142 reclassification).

## VERDICT: 3/3

PASS: picklog activity 8th consecutive (22M/19P/20S + repeating 11 L
rows), close-write 26th, economy +278 with BOTH-ARM floor widely met
(18atk/11sell). PASS (side): fleet 8th straight positive, loot evidence
now 2-window running. Knife FAIL (Otto's call pending).

## Sustained-population evidence (roadmap 2)

Legs 104-150: 19 validated windows across 9 days at 29 agents; picklog
activity decisive 8 legs running; receipt streak 26 post-fix.

## Next concrete actions

1. Purchaser-pooling decision (Otto) — sole blocker on knife->equip.
2. Server-side :8091 inspection during a live window (Otto's call);
   login-wave TRANSPORT DOWN now a 2-leg signature.
3. Leg-151 stage at Saturday's morning planning wake ([[5,9.0,10.5]]).
