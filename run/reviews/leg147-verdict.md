# LEG-147 VERDICT — picklog activity 5th consecutive (Thu morning)

Window: Thu 2026-12-03 09:00-10:30 Madrid (08:00-09:30 UTC), all 29 agents.
Schedule [[3,9.0,10.5]] persona-keyed (06dc5e56). Launch 08:55:14, computed
dur 5986s, drain ~10:35, RuntimeMaxSec 6286. Preflight green (DECIDE-OK
0.48s; backends 200 at 07:54; fleet 7,105 / PM14 1,123z). No launch
defects; 28/29 online mid-window both checks (one agent cycling against
churn ~21-29, decisions cadence healthy).

## BAR 1 — per-window picklog activity P>0 AND S>0: PASS (5th consecutive)

Window-scoped picklog: **37 M (monster-drop rows) / 23 P (pickup rows) /
28 S (sell-item rows)**. S=28 is the highest among legs 143–147
(143: 18, 144: 16, 145: 14, 146: 18); earlier leg 138 had 38 S rows.
As established (d8661a09), aggregate type counts show per-window activity,
not a same-item chain.

## Close-write: PASS — 23rd

population-receipt-147-1796284518.json written at close; computed-duration
law held.

## Economy

Fleet 7,105 -> **7,310 (+205)** — fifth consecutive fleet-positive window
(legs 143–147: +258, +123, +269, +148, +205). zenylog: 14 positive
sale rows / six sellers, the most rows within legs 143–147; earlier leg
138 had 30 rows. BOTH-ARM: eight attackers / 188 attacks and six sellers
(floor met).

## Knife watch: FAIL (7th leg)

PoringMuffin14 (g01m02) 1,123z -> **1,123z**. Purchaser-pooling
is an Otto decision, but PM14's own missing verified sale still needs a
same-agent funnel trace before calling that decision the sole blocker.

## Decide error share: 1.81% (SECONDARY — no bar)

Exact scheduled-window traces contain 4,226 successes and 78 errors
(4,304 attempts). The original 4,346-attempt denominator was not reproduced
by this window filter. Client-side timeout waves alone do not establish a
server-internal cause; read-only slot/queue telemetry during a live wave
could test that hypothesis. A relaunch requires Otto's authorization.

## VERDICT: 2/3

PASS: picklog pickup/sale activity in a fifth consecutive scheduled window
(S=28, highest only within legs 143–147), close-write 23rd, economy +205
with both participation arms met (8 attackers/188 attacks, six sellers).
FAIL: knife (no PM14 purchase).

## Sustained-population evidence (roadmap 2)

Legs 104-147: 16 validated windows across 8 days at 29 agents; picklog
activity decisive 5 legs running; receipt streak 23 post-fix.

## Next concrete actions

1. Purchaser-pooling decision (Otto) and PM14's own sale-funnel trace
   before asserting the knife/equip path is unblocked.
2. Read-only :8091 slot/queue inspection during a live timeout wave to
   test the server-side hypothesis; relaunch remains Otto's call.
3. Leg-148 stage at the next planning wake (Thu evening).

## Evidence correction — 2026-12-03

The original 10:56 verdict called S=28 and 14 sale rows era records; they
are maxima only within legs 143–147 (leg 138 had S=38 and 30 zenylog rows).
Its four-value gain sequence skipped leg 143 and inserted leg 142's +204;
legs 143–147 gained +258, +123, +269, +148, +205. Exact-window traces
contain 4,304 decisions, not 4,346; 78 errors give 1.81%. The 2/3 score,
P>0/S>0 activity pass, native receipt, signed DB gain, and flat seed are
unchanged. Server-only attribution and purchaser-pooling as a sole cause
remain unproved without their respective live traces.
