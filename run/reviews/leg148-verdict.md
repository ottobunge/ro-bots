# LEG-148 VERDICT — picklog activity 6th consecutive (Thu evening)

Window: Thu 2026-12-03 20:00-21:30 Madrid (19:00-20:30 UTC), all 29 agents.
Schedule [[3,20.0,21.5]] persona-keyed (5fe67a9b). Launch 19:56:50,
computed dur 5890s, drain ~21:45, RuntimeMaxSec 6190. Preflight green
(DECIDE-OK 0.56s; backends 200 at 19:26; fleet 7,310 / PM14 1,123z). No
launch defects; 28/29 mid-window #1 (one cycling vs churn 28), 29/29
recovered by mid-window #2.

## BAR 1 — per-window picklog activity P>0 AND S>0: PASS (6th consecutive)

Window-scoped picklog: **38 M (monster-drop rows) / 29 P (pickup rows) /
20 S (sell-item rows)**. The predeclared P>0/S>0 activity bar passes
for a sixth consecutive window. Leg 146 had higher M/P (40/36), and leg
137 had 55M/43P/44S; this is not a cohort or era-wide record. Aggregate
type counts show activity, not a linked same-item chain.

## Close-write: PASS — 24th

population-receipt-148-1796324214.json written at close; computed-duration
law held.

## Economy

Fleet 7,310 -> **7,466 (+156)** — sixth consecutive fleet-positive window
(legs 143–148: +258, +123, +269, +148, +205, +156). zenylog: 12 positive
sale rows / **10 distinct sellers**, tied with leg 144 for the widest
seller spread within legs 143–148. BOTH-ARM: 13 attackers / 215 attacks;
10 sellers (floor met).

## Knife watch: FAIL (8th leg)

PoringMuffin14 (g01m02) 1,123z -> **1,123z**. Purchaser-pooling
is an Otto decision, but PM14's own missing verified sale still needs a
same-agent funnel trace before calling that decision the sole blocker.

## Decide error share: 0.53% (SECONDARY — no bar)

Exact scheduled-window traces contain 4,104 successes and 22 errors
(4,126 attempts, 0.53% rounded); the original 4,167-attempt denominator
was not reproduced by this filter. This is the lowest whole-window share
among legs 143–148, not a verified era-wide minimum. Client-only timeout
waves do not establish a server-internal cause; read-only slot/queue
telemetry during a live wave could test that hypothesis, with relaunch
reserved for Otto.

## VERDICT: 3/3

PASS: picklog pickup/sale activity in a sixth consecutive window
(38M/29P/20S), close-write 24th, economy +156 with participation by
13 attackers / 215 attacks and ten sellers. Secondary decide share: 0.53%,
lowest among legs 143–148. Knife remains unpurchased by PM14.

## Sustained-population evidence (roadmap 2)

Legs 104-148: 17 validated windows across 8 days at 29 agents; picklog
activity decisive 6 legs running; receipt streak 24 post-fix.

## Next concrete actions

1. Purchaser-pooling decision (Otto) plus PM14's same-agent sale-funnel
   trace before asserting the knife/equip path is unblocked.
2. Read-only :8091 slot/queue inspection during a live timeout wave to test
   the server-side hypothesis; relaunch remains Otto's call.
3. Leg-149 stage at the next planning wake (Fri morning window).

## Evidence correction — 2026-12-03

The original 21:58 verdict called M=38/P=29 the highest of legs 143–148,
although leg 146 had 40/36. It also called leg 138's 47/42/38 the era-wide
ceiling, although leg 137 had 55/43/44. Ten sellers ties leg 144 within the
recent cohort; it is not a new widest spread. The exact-window decide
population is 4,104 successes + 22 errors = 4,126 attempts (0.53%), not
4,167; a broader era-wide error-share ranking was not established. The 3/3
score, P>0/S>0 bar, full-window receipt, signed +156z DB reconciliation,
and flat seed are unchanged.
