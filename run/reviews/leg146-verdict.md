# LEG-146 VERDICT — picklog activity 4th consecutive (Wed evening)

Window: Wed 2026-12-02 20:00-21:30 Madrid (19:00-20:30 UTC), all 29 agents.
Schedule [[2,20.0,21.5]] (e87f0ee6 + schedule-shape fix). Launch 19:54:09,
computed dur 6051s, drain ~21:50, RuntimeMaxSec 6351. Preflight green
(DECIDE-OK 0.57s, :8092 200). NOTE: first launch attempt 19:52:33 failed
on a bare-list schedule shape; fixed and relaunched 19:54:09, before the
20:00 open. The native receipt spans the entire scheduled window and ends
at 21:30:00; no window head was lost.

## BAR 1 — per-window picklog P>0 AND S>0: PASS (4th consecutive)

Window-scoped picklog: **40 M (monster-drop rows) / 36 P (pickup rows) /
18 S (sell-item rows)** — highest M and P among legs 143–146, with S tied
to leg 143. The predeclared P>0/S>0 activity bar passes again; aggregate
type counts do not establish a same-item drop-to-pickup-to-sale chain.
Earlier leg 138 logged 47 M / 42 P, so this is not an era-wide record.

## Close-write: PASS — 22nd

population-receipt-146-1796237655.json written at close; computed-duration
law held.

## Economy

Fleet 6,957 -> **7,105 (+148)** — fourth consecutive fleet-positive window.
zenylog window rows: nine positive sales / seven sellers. BOTH-ARM combat:
13 attackers / 218 attacks (above leg 144's 8/170, but below leg 138's
25 attackers / 491 authored attacks).

## Knife watch: FAIL (6th leg)

PoringMuffin14 (g01m02) 1,123z -> **1,123z**. Purchaser-pooling
remains an Otto decision, but PM14's own no-sale result needs a same-agent
sale-funnel trace before treating pooling as the only blocker.

## Decide error share: 0.99% (SECONDARY — no bar)

Exact scheduled-window traces contain 4,183 successes and 42 errors
(4,225 attempts, 0.99%). The original 4,255-attempt count was not
reproduced by this filter. This is not the era's first sub-1% warm window:
leg 136 recorded 41/4,427 = 0.93%. Client-only timeout waves do not
establish a server-internal cause; read-only slot/queue telemetry during a
live wave would test that hypothesis, with relaunch reserved for Otto.

## VERDICT: 3/3 (launch defect self-inflicted and corrected same-turn)

PASS: predeclared P>0/S>0 activity (fourth consecutive window),
close-write 22nd, economy +148 with participation by 13 attackers and
seven sellers. The first launch's schedule-shape defect was repaired before
the scheduled open; the native receipt covers 20:00–21:30 in full.

## Sustained-population evidence (roadmap 2)

Legs 104-146: 15 validated windows across 7 days at 29 agents; picklog
pickup/sale activity in four consecutive windows; receipt streak 22
post-fix.

## Next concrete actions

1. Purchaser-pooling decision (Otto) plus PM14's own sale-funnel trace.
2. Read-only :8091 slot/queue inspection during a live timeout wave to test
   server-side attribution; relaunch remains Otto's call.
3. Leg-147 stage at the next planning wake (Thu morning window).

## Evidence correction — 2026-12-02

The original 21:53 verdict called the first launch's six pre-window minutes
"lost window head," the 40M/36P/18S aggregate an era-record same-item chain,
and 13 attackers era-best. The successful runner began 19:54, before the
20:00 scheduled open; older leg 138 had 47M/42P and 25 attackers. The
predeclared P>0/S>0 bar and 3/3 score remain, but item linkage and all-time
records are not established. The exact-window decide denominator is 4,225,
not 4,255; the rounded 0.99% rate is unchanged. Leg 136 previously had
0.93%. No receipt, DB total, or seed balance was changed.
