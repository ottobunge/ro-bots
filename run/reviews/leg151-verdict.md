# LEG-151 VERDICT — picklog activity 9th consecutive (Sat morning)

Window: Sat 2026-12-05 09:00-10:30 Madrid (08:00-09:30 UTC), all 29 agents.
Schedule [[5,9.0,10.5]] persona-keyed (008257fa). Launch 08:03:29 (early,
launch-now law; window opened 09:00, no head lost), computed dur 9090s,
RuntimeMaxSec 9390. Preflight green (DECIDE-OK; 8091/8092 200; fleet
7,950 / PM14 1,123z). Mid-windows: 28/29 at 09:03, **29/29 at 09:33**,
2,419 decisions by then.

## BAR 1 — per-window picklog activity P>0 AND S>0: PASS (9th consecutive)

Exact-window picklog: **42 M / 29 P / 27 L / 27 S**. The P>0/S>0
activity bar passes for a ninth consecutive scheduled window. L logs
consumed monster pick/drop (`rathena/src/map/log.cpp:79`, `mob.cpp:2587`),
not a player's acquired item; L rows existed in all legs 143–148, with
leg 144 already at 35. A sequence 4→11→27 across legs 149–151 is not
proof of a newly established drop-to-pickup link. Aggregate counts do not
link a particular item through receipt and sale. Leg 137's 55M/43P/44S
exceeds leg 138's 47M/42P/38S; leg 138 was not an era-wide ceiling.

## Close-write: PASS — 27th

population-receipt-151-1796454215.json self-written at the scheduled
close; computed-duration law held. Two personas were offline at receipt
close (`pop_0003_g00m00`, `pop_0069_g01m01`), so this does not certify
29/29 online continuity.

## Economy

Fleet 7,950 -> **8,148 (+198)** — ninth consecutive fleet-positive
window. zenylog: 16 positive sale rows / 11 distinct sellers. BOTH-ARM:
**17 attackers / 246 attacks**; 11 sellers.

## Knife watch: FAIL (11th leg)

PoringMuffin14 (g01m02) 1,123z -> 1,123z. purchaser-pooling remains
AWAITING OTTO.

## Decide error share: 2.58% (SECONDARY — no bar)

Exact scheduled-window traces contain 5,103 successes and 135 errors
(5,238 attempts); the original 5,273 included 35 successful responses
in the 09:30–09:31 UTC post-window minute. The 29 uppercase TRANSPORT DOWN
summaries recur in every recent leg, including low-error leg 148; this
runner also logged 293 lowercase rebuild schedules and closed two agents
offline. Thus neither a one-shot login wave nor a server-internal cause is
established. Read-only slot/queue telemetry during a live timeout wave
could test the server hypothesis without restarting shared services.

## VERDICT: 3/3

PASS: P>0/S>0 picklog activity in a ninth consecutive scheduled window
(42M/29P/27S/27L), close-write 27th, economy +198 with participation by
17 attackers and 11 sellers. The L rows do not establish a player pickup
chain; two agents were offline at close. Knife remains unpurchased by PM14.

## Sustained-population evidence (roadmap 2)

Legs 104–151: 20 receipt-backed windows across 10 days with a 29-persona
roster; picklog P/S activity in nine consecutive scheduled windows and a
27-receipt write streak. Leg 151 closed with two personas offline, so its
full-roster online continuity was not established.

## Next concrete actions

1. Purchaser-pooling decision (Otto) plus PM14's same-agent sale-funnel
   trace before asserting the knife/equip path is unblocked.
2. Read-only :8091 slot/queue inspection during a live decide timeout wave
   to test server-side attribution; relaunch remains Otto's call.
3. Leg-152 stage at Sunday's morning planning wake ([[6,9.0,10.5]]).

## Evidence correction — 2026-12-05

The original verdict again promoted L rows into player drop-to-pickup proof;
L is consumed monster pick/drop at this pin and was present throughout legs
143–148 (leg 144 had 35, above this leg's 27). Exact-window decisions were
5,103 successes/135 errors (5,238 attempts, 2.58%); 35 extra successes
occurred in the first post-window minute. All recent legs logged 29
uppercase transport summaries, including low-error leg 148; this runner
logged 293 repeated rebuilds and closed two agents offline, so neither a
one-shot recovery nor a causal link to server-internal stalls is established.
The 3/3 score, P>0/S>0 activity bar, native receipt, DB-backed +198z and flat
seed remain unchanged.
