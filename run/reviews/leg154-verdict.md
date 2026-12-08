# LEG-154 VERDICT — picklog activity 12th consecutive; fleet +312 (Tue evening)

Window: Tue 2026-12-08 20:00-21:30 Madrid (19:00-20:30 UTC), all 29 agents.
Schedule [[1,20.0,21.5]] persona-keyed (14f5ed7d, generated from leg-153's
file with day 0->1). Launch 18:49:37 per the launch-now law (preflight
green: DECIDE-OK 1.01s answers=10; 8091/8092 200; fleet 8,618 = baseline;
PM14 1,123z), computed dur 9923s, RuntimeMaxSec 10223, invocation
e92b4ef70d0845628cee610beda19c8b. Mid-windows: 28/29 online at 20:16,
27/29 at 20:46, 29/29 at 21:16 (3,777 decisions by then). Clean close —
receipt self-written, runner drained normally.

## BAR 1 — per-window picklog activity P>0 AND S>0: PASS (12th consecutive)

Exact scheduled window [19:00,20:30) UTC picklog: **51 M / 46 P /
39 L / 37 S** — era-high M, P and L counts (comparisons bounded to legs
143-153: prior best M 42 (151), P 36 (146), L 27 (151)). Leg 138
(47M/42P, 38 S, 30 zenylog rows) stays the historical ceiling reference.
Single [open, close) interval enforced. L rows log consumed monster
pick/drop (`rathena/src/map/log.cpp:79`, `mob.cpp:2587`), not player
acquisition — the L count is evidence of server-side drop activity, not
a same-item chain proof.

## BAR 2 — close-write: PASS — 30th consecutive

population-receipt-154-1796752181.json self-written at scheduled close
(21:31 Madrid); computed-duration law held (9923/10223). `offline_agents`
EMPTY at receipt close — every one of the 29 finished the window online
(leg-152's close-offline caveat does not apply).

## Transport — 29 one-shot recoveries (6th leg of the named signature)

TRANSPORT DOWN total 29, settled by 20:46, no flapping; tracebacks
29 -> 44 -> 58 -> 67 (PlayingBackendError decide-path failures inside
the same login wave). transport_recovery: 29/29 agents, all
`exhausted: False`. This is the 6th consecutive leg (149-154) of the
window-open login-wave signature feeding Otto's pending :8091
inspection case. No new error class.

## Economy

Fleet 8,618 -> **8,930 (+312)** — twelfth consecutive fleet-positive
window (24 validated windows 104-154 across 13 days). zenylog: 20 rows
+312z. Seed rebased from full per-char readback: flat persona-keyed
dict, assert 29 / total 8,930. **PM14 1,123 -> 1,139z (+16)** — her
first sell conversion of the knife-stall era (loot -> sell arm live);
knife purchase still FAIL (14th leg; 111z short of 1,250z item 1204,
purchaser-pooling still awaiting Otto).

## Combat + loot (receipt swing_conversion_v1)

Steps 30,195, step_errors 0. Fleet wire totals: drops_seen **90**,
fleet_attempted **78** -> **76 successes (97.4% success rate)**; agent
51 attempted -> 46. Per-agent kill credits sum ~30+ (top: g02m02 7,
g03m03 5, g01m01 4, g01m02 4, g02m00 3); species spread Thief Bug /
Lunatic / Pupa / Poring / Green Plant across prt_fild05/06/08 — the
field-release chain works from the pop_0069 cohort too. Pickup proof
taps: `collection_animation` and `succeeded` evidence on 30 converted
drops; refusal classes named (authored_action 5, walk_arrival_gate 3,
unknown 3, ownership_ceded 2, pose_gate 1) — `ownership_ceded` is the
deduplication working as designed (a nearer agent converted the drop).

## Decide health (secondary lane)

Window decodes: ok 4,375 / err 69 = **1.55%** (error-field split),
within the TD-wave band (legs 149-153 read 1.13-3.04% with the same
login-wave confound); server-side stall-wave lane stays closed,
client-side slices stay stopped.

## Bars not attempted this leg

Knife purchase (awaiting Otto), WoE, dashboard control, benchmarks —
unchanged backlog.

Next: leg-155 Wed evening, window to be set at the planning wake.
