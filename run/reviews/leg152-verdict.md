# LEG-152 VERDICT — picklog activity 10th consecutive; fleet +174 (Sun morning)

Window: Sun 2026-12-06 09:00-10:30 Madrid (08:00-09:30 UTC), all 29 agents.
Schedule [[6,9.0,10.5]] persona-keyed (302e9562). Launch 08:38:12,
computed dur 7008s, RuntimeMaxSec 7308. Preflight green (DECIDE-OK;
8091/8092 200; fleet 8,148 / PM14 1,123z). Mid-windows: 28/29 at 09:07,
28/29 at 09:38, 2,392 decisions by then. Clean close — receipt self-
written, runner drained normally.

## BAR 1 — per-window picklog activity P>0 AND S>0: PASS (10th consecutive)

Exact scheduled window [08:00,09:30) UTC picklog: **35 M / 30 P /
17 L / 25 S**. The original 37 M / 32 P included two M and two P
from 09:31 UTC after window close. The P>0/S>0 activity bar still passes.
L logs consumed monster pick/drop (`rathena/src/map/log.cpp:79`,
`mob.cpp:2587`), not player acquisition; L rows existed in all legs
143–148 (leg 144 had 35). The 4→11→27→17 L sequence across 149–152
does not prove a linked drop-to-pickup hop. Leg 137's 55M/43P/44S
exceeds leg 138's 47M/42P/38S; leg 138 was not an era-wide ceiling.

## Close-write: PASS — 28th

population-receipt-152-1796542697.json self-written at scheduled
close; computed-duration law held (7008/7308). `pop_0069_g03m03` was
offline at receipt close, so this does not certify 29/29 online continuity.

## Economy

Fleet 8,148 -> **8,322 (+174)** — tenth consecutive fleet-positive
window. zenylog: 16 sale rows / 11 distinct sellers. BOTH-ARM:
**12 attackers / 281 attacks**; 11 sellers.

## Knife watch: FAIL (12th leg)

PoringMuffin14 (g01m02) 1,123z -> 1,123z. purchaser-pooling remains
AWAITING OTTO.

## Decide error share: 3.06% (SECONDARY — no bar)

Exact scheduled-window traces contain 4,875 successes and 154 errors
(5,029 attempts). The original 5,065 included 36 successes from the
09:30–09:31 UTC post-window minute. All recent legs logged 29 uppercase
TRANSPORT DOWN summaries, including low-error leg 148; this runner also
logged 341 lowercase rebuild schedules and closed one agent offline.
Thus neither a no-flapping login wave nor a causal link to server-internal
decide stalls is established. Read-only slot/queue telemetry during a
live timeout wave could test the server-side hypothesis.

## VERDICT: 3/3

PASS: P>0/S>0 picklog activity in a tenth consecutive scheduled window
(35M/30P/25S/17L), close-write 28th, economy +174 with participation by
12 attackers and 11 sellers. The L rows do not prove a player pickup
chain; one persona was offline at close. PM14 did not buy the Knife.

## Sustained-population evidence (roadmap 2)

Legs 104–152: 21 receipt-backed windows across 11 days with a 29-persona
roster; P/S activity in ten consecutive scheduled windows, receipt write
streak 28. Leg 152 closed with one persona offline, so full-roster online
continuity for this window was not established.

## Next concrete actions

1. Purchaser-pooling decision (Otto) plus PM14's same-agent sale-funnel
   trace before asserting the knife/equip path is unblocked.
2. Read-only :8091 slot/queue inspection during a live decide timeout wave
   to test server-side attribution; relaunch remains Otto's call.
3. Leg-153 stage at next planning wake (Mon evening [[0,20.0,21.5]]).

## Evidence correction — 2026-12-06

The original verdict again promoted L rows into player drop-to-pickup proof;
L is consumed monster pick/drop, with older legs 143–148 already logging
it. The picklog query extended into the 09:31 UTC drain, adding 2 M and
2 P to the scheduled [08:00,09:30) counts of 35M/30P/17L/25S. Exact-window
decisions were 4,875 successes / 154 errors (5,029 attempts, 3.06%);
36 successes in the first post-window minute inflated the original
denominator. Uppercase transport summaries were 29 in every recent leg,
while this leg logged 341 repeated rebuilds and one offline at close.
Thus no one-shot or server-internal causal attribution follows. The 3/3
score, P>0/S>0 activity pass, receipt, DB-backed +174z, and flat seed
remain unchanged.
