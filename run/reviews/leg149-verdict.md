# LEG-149 VERDICT — picklog activity 7th consecutive + FIRST LOOT ROWS (Fri morning)

Window: Fri 2026-12-04 09:00-10:30 Madrid (08:00-09:30 UTC), all 29 agents.
Schedule [[4,9.0,10.5]] persona-keyed (f6df44b8). Launch 08:29:08
(early, launch-now law; window opened 09:00, no head lost), computed dur
7552s, RuntimeMaxSec 7852. Preflight green (DECIDE-OK; 8091/8092 200;
fleet 7,466 / PM14 1,123z).

## BAR 1 — per-window picklog activity P>0 AND S>0: PASS (7th consecutive)

Window-scoped picklog: **30 M / 24 P / 30 S / 4 L**. S=30 is the highest
within legs 143-149 (147 had 28; leg-138's 38 S remains the era-wide
ceiling). NEW SIGNAL: **4 L (loot) rows — the first loot-type rows of the
era** (legs 143-148 showed zero L); this is direct server-side evidence
for the drop->pickup hop that leg-37 named unproven. Aggregate type
counts remain activity, not a same-item chain (claim-bounding per
7d5e49fa).

## Close-write: PASS — 25th

population-receipt-149-1796369362.json written at close; computed-duration
law held.

## Economy

Fleet 7,466 -> **7,672 (+206)** — seventh consecutive fleet-positive
window. zenylog: 18 positive sale rows / 10 distinct sellers. BOTH-ARM:
**24 attackers / 196 attacks** (attacker count doubled vs leg-148's 13);
10 sellers.

## Knife watch: FAIL (9th leg)

PoringMuffin14 (g01m02) 1,123z -> 1,123z. purchaser-pooling remains
AWAITING OTTO.

## Decide error share: 2.50% (SECONDARY — no bar)

4,518 decides / 113 errors — back above the 1-2% band after leg-148's
0.53%. Correlated signature: **29 TRANSPORT DOWN at the window-open login
wave** (one keepalive drop per agent, all recovered via ConnectBackoff,
no flapping after the wave; legs 143-148 had 0). The cold-reconnect
wave is the named confound; lane remains server-side stall-wave.

## VERDICT: 3/3

PASS: picklog activity 7th consecutive (30M/24P/30S + first-ever 4 L
rows), close-write 25th, economy +206 with BOTH-ARM floor widely met
(24atk/10sell). PASS (side): fleet 7th straight positive. Knife FAIL
(Otto's call pending).

## Sustained-population evidence (roadmap 2)

Legs 104-149: 18 validated windows across 9 days at 29 agents; picklog
activity decisive 7 legs running; receipt streak 25 post-fix.

## Next concrete actions

1. Purchaser-pooling decision (Otto) — sole blocker on knife->equip.
2. Server-side :8091 inspection during a live window (Otto's call);
   leg-149's login-wave TRANSPORT DOWN signature is fresh evidence for it.
3. Leg-150 stage at the evening planning wake ([[4,20.0,21.5]]).
