# LEG-150 VERDICT — picklog activity 8th consecutive; fleet +278 (Fri evening)

Window: Fri 2026-12-04 20:00-21:30 Madrid (19:00-20:30 UTC), all 29 agents.
Schedule [[4,20.0,21.5]] persona-keyed (1e0f6b0d). Launch 19:31:23 (early,
launch-now law; window opened 20:00, no head lost), computed dur 7417s,
RuntimeMaxSec 7717. Preflight green (DECIDE-OK; 8091/8092 200; fleet
7,672 / PM14 1,123z). Mid-windows: 13/29 at open (login ramp), **29/29
online at 20:31**, 1,660 decisions by then.

## BAR 1 — per-window picklog activity P>0 AND S>0: PASS (8th consecutive)

Exact-window picklog: **22 M / 19 P / 20 S / 11 L**. P>0/S>0
establishes pickup and sale activity in the scheduled window, not a linked
item chain. L rows are consumed monster pick/drop records at this server
pin (`rathena/src/map/log.cpp:79`, `mob.cpp:2587`), not player pickup
receipts; legs 143–148 all had L rows before leg 149. Leg 137's
55M/43P/44S exceeds leg 138's 47M/42P/38S; leg 138 is not an
era-wide ceiling.

## Close-write: PASS — 26th

population-receipt-150-1796409089.json self-written at close (runner
inactive after drain); computed-duration law held.

## Economy

Fleet 7,672 -> **7,950 (+278)** — eighth consecutive fleet-positive
window and the largest gain within legs 143–150 (leg 145 +269 next;
leg 136 +645 predates this cohort). zenylog: 17 positive sale rows /
**11 distinct sellers**, highest within legs 143–150. BOTH-ARM:
**18 attackers / 156 attacks**; 11 sellers.

## Knife watch: FAIL (10th leg)

PoringMuffin14 (g01m02) 1,123z -> 1,123z. Purchaser-pooling is
an Otto decision, but PM14's own no-sale funnel needs a same-agent trace
before that decision can be called the sole blocker.

## Decide error share: 1.76% (SECONDARY — no bar)

Exact scheduled-window traces contain 4,358 successes and 78 errors
(4,436 attempts). The original 4,465-attempt count included 29 successful
responses in the 20:30–20:31 UTC post-window minute. The 29 uppercase
TRANSPORT DOWN lines summarize agents; 351 lowercase rebuild-scheduled
events occurred across the runner log, so this was not a one-shot login
wave without flapping. All agents were online at receipt close. Each recent
leg 143–149 also logged 29 uppercase summaries. Neither game keepalive
churn nor client-only decide timeouts establishes a server-internal cause;
read-only slot/queue telemetry during a live wave can test it.

## VERDICT: 3/3

PASS: picklog P>0/S>0 activity in an eighth consecutive scheduled window
(22M/19P/20S/11L), close-write 26th, economy +278 with both participation
arms met (18 attackers/11 sellers). Fleet zeny increased for an eighth
straight window. The L rows do not certify player pickup or a linked item
chain; PM14 still did not buy the Knife.

## Sustained-population evidence (roadmap 2)

Legs 104-150: 19 validated windows across 9 days at 29 agents; picklog
activity decisive 8 legs running; receipt streak 26 post-fix.

## Next concrete actions

1. Purchaser-pooling decision (Otto) plus PM14's same-agent sale-funnel
   trace before asserting the knife/equip path is unblocked.
2. Read-only :8091 slot/queue inspection during a live decide timeout wave
   to test server-side attribution; relaunch remains Otto's call.
3. Leg-151 stage at Saturday's morning planning wake ([[5,9.0,10.5]]).

## Evidence correction — 2026-12-04

The original verdict carried forward the already-withdrawn "first L rows"
claim from leg 149. L is consumed monster pick/drop on this server, and
L rows existed in every leg 143–148; they are not player pickup proof.
Within legs 143–150, +278z exceeds leg 145's +269z, so it is the largest,
not second-largest, gain in that cohort. Exact-window decide responses total
4,436 (4,358 successes / 78 errors, 1.76%); the extra 29 successes in the
original denominator belong to 20:30–20:31 UTC after scheduled close.
The 29 uppercase transport summaries occurred in every recent leg and
coexist with 351 repeated rebuild schedules here; no one-shot or
server-internal cause follows. The 3/3 score, P>0/S>0 activity pass, native
receipt, +278z DB reconciliation and flat seed are unchanged.
