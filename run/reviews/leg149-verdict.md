# LEG-149 VERDICT — picklog activity 7th consecutive (Fri morning)

Window: Fri 2026-12-04 09:00-10:30 Madrid (08:00-09:30 UTC), all 29 agents.
Schedule [[4,9.0,10.5]] persona-keyed (f6df44b8). Launch 08:29:08
(early, launch-now law; window opened 09:00, no head lost), computed dur
7552s, RuntimeMaxSec 7852. Preflight green (DECIDE-OK; 8091/8092 200;
fleet 7,466 / PM14 1,123z).

## BAR 1 — per-window picklog activity P>0 AND S>0: PASS (7th consecutive)

Exact scheduled window [08:00,09:30) UTC picklog: **27 M / 22 P /
30 S / 4 L**. The original 30 M / 24 P included three M and two P rows
from the 09:30–09:31 post-window drain. S=30 is highest among legs 143–149,
not era-wide (leg 137 logged S=44). L rows are not new: each leg 143–148
had them (2, 35, 4, 30, 21, 18 respectively). At this rAthena pin,
`LOG_TYPE_LOOT` maps to L for consumed monster pick/drop
(`rathena/src/map/log.cpp:79`, `mob.cpp:2587`); it is not a player pickup
or a same-item drop-to-pickup proof. The predeclared P>0/S>0 activity bar
still passes; aggregate counts do not link individual items.

## Close-write: PASS — 25th

population-receipt-149-1796369362.json written at close; computed-duration
law held.

## Economy

Fleet 7,466 -> **7,672 (+206)** — seventh consecutive fleet-positive
window. zenylog: 18 positive sale rows / 10 distinct sellers. BOTH-ARM:
**24 attackers / 196 attacks** (up from leg 148's 13 attackers);
10 sellers.

## Knife watch: FAIL (9th leg)

PoringMuffin14 (g01m02) 1,123z -> 1,123z. purchaser-pooling remains
AWAITING OTTO.

## Decide error share: 2.53% (SECONDARY — no bar)

Exact scheduled-window traces contain 4,353 successes and 113 errors
(4,466 attempts). The original 4,518-attempt denominator includes 52
successful responses in the 09:30–09:31 post-window minute. The 29 uppercase
TRANSPORT DOWN lines are per-agent summaries, not one-and-done recoveries:
393 lowercase rebuild-scheduled events occurred across the runner log, with
some near its end; `pop_0003_s00` was offline at receipt close. Each recent
leg 143–148 also logged 29 uppercase summaries. Neither the game keepalive
churn nor client-only decide timeouts locates a server-internal cause;
read-only slot/queue telemetry during a live wave can test that hypothesis.

## VERDICT: 3/3

PASS: picklog P>0/S>0 activity in a seventh consecutive scheduled window
(27M/22P/30S/4L), close-write 25th, economy +206 with both participation
arms met (24 attackers/ten sellers). One agent was offline at close, so this
is not 29/29 continuous online coverage. Knife remains unpurchased by PM14.

## Sustained-population evidence (roadmap 2)

Legs 104–149: 18 receipt-backed windows across 9 days with a 29-persona
roster; picklog P/S activity in seven consecutive scheduled windows, receipt
streak 25. Leg 149 closed with one persona offline, so full-roster online
continuity for that window was not established.

## Next concrete actions

1. Purchaser-pooling decision (Otto) plus PM14's own sale-funnel trace
   before asserting the knife/equip path is unblocked.
2. Read-only :8091 slot/queue inspection during a live decide timeout wave
   to test the server-side hypothesis; relaunch remains Otto's call.
3. Leg-150 stage at the evening planning wake ([[4,20.0,21.5]]).

## Evidence correction — 2026-12-04

The original 11:00 verdict included the first post-window minute in its
picklog and decide counts: 09:30–09:31 UTC added 3 M, 2 P, and 52 successful
decisions. The exact scheduled-window counts are 27M/22P/30S/4L and 4,353
successes/113 errors (4,466 attempts, 2.53%). L is not a first-ever player
loot event: prior legs 143–148 all logged L, and the pinned server maps it
to consumed monster pick/drop. Every recent leg 143–148 logged 29 uppercase
transport summaries; leg 149 also logged 393 repeated rebuild schedules and
one agent was offline at receipt close. Thus neither one-shot recovery nor a
server-internal stall follows from those console lines. The predeclared
P>0/S>0 bar, 3/3 score, full-window receipt, DB-backed +206z and flat seed
remain unchanged.
