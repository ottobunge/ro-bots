# LEG-146 VERDICT — picklog chain 4th consecutive, biggest yet (Wed evening)

Window: Wed 2026-12-02 20:00-21:30 Madrid (19:00-20:30 UTC), all 29 agents.
Schedule [[2,20.0,21.5]] (e87f0ee6 + schedule-shape fix). Launch 19:54:09,
computed dur 6051s, drain ~21:50, RuntimeMaxSec 6351. Preflight green
(DECIDE-OK 0.57s, :8092 200). NOTE: first launch attempt 19:52:33 FAILED on
the coordinator's stale bare-list schedule shape (the seed-gate slice moved
the contract to persona-keyed dicts); fixed and relaunched 19:54:09 — ~6 min
of window head lost, runner covered the full remainder (29/29 online).

## BAR 1 — per-window picklog P>0 AND S>0: PASS (4th consecutive)

Window-scoped picklog: **40 M (monster-drop rows) / 36 P (pickup rows) /
18 S (sell-item rows)** — the biggest chain in the series (143: 22/20/18,
144: 28/18/16, 145: 19/15/14).

## Close-write: PASS — 22nd

population-receipt-146-1796237655.json written at close; computed-duration
law held.

## Economy

Fleet 6,957 -> **7,105 (+148)** — fourth consecutive fleet-positive window
(269, 148 after 204/258). zenylog window rows: 9 sells / 7 sellers (BOTH-ARM
seller floor met). BOTH-ARM combat: 13 attackers / 218 attacks — strongest
attack participation in the era (leg-144: 8/170).

## Knife watch: FAIL (6th leg)

PoringMuffin14 (g01m02) 1,123z -> **1,123z**. purchaser-pooling remains
AWAITING OTTO — the knife/equip arc is the last economy link gated on that
decision.

## Decide error share: 0.99% (SECONDARY — no bar)

4,255 decides / 42 errors — first sub-1% warm window of the era
(1.53 -> 2.08 -> 1.93 -> 1.36 -> 0.99); lane remains server-side
stall-wave (leg-142 reclassification), awaiting Otto's :8091 inspection.

## VERDICT: 3/3 (launch defect self-inflicted and corrected same-turn)

PASS: picklog chain (4th consecutive, record 40M/36P/18S), close-write
22nd, economy +148 with BOTH-ARM floor met (13atk/218, 7 sellers).
CAVEAT: ~6 min of window head lost to the staging-shape crash; schedule
staging now verified against the persona-keyed contract.

## Sustained-population evidence (roadmap 2)

Legs 104-146: 15 validated windows across 7 days at 29 agents; picklog
chain decisive 4 legs running; receipt streak 22 post-fix.

## Next concrete actions

1. Purchaser-pooling decision (Otto) — sole blocker on knife->equip.
2. Server-side :8091 inspection during a live window (Otto's call).
3. Leg-147 stage at the next planning wake (Thu morning window).
