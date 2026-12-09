# LEG-155 VERDICT — picklog activity 13th consecutive; fleet +255 (Wed evening)

**Bar: 3/3 PASS** — picklog activity (P>0 AND S>0), close-write receipt 31st, seed baseline rebased 8,930 → 9,185.

Window: Wed 2026-12-09 20:00–21:30 Madrid (`[[2,20.0,21.5]]`, weekday()=2 verified live). Launch 18:47:27 (launch-now, ~73 min early), dur=10053 / RuntimeMaxSec=10353, unit leg155-runner, invocation `542a631bb7104f06bd70b0606e7e344e`. No reboot confound (next Monday reboot Dec 14).

## Numbers

- Receipt: `run/plain_host_receipts/population-receipt-155-1796838451.json` — self-written 21:31, **close-write 31st** (legs 141–155), `offline_agents` EMPTY (all 29 finished online).
- Steps 31,328, step errors **0**.
- Picklog [2026-12-09 19:00–20:30 UTC]: **27 M / 23 P / 9 L / 23 S** — bar PASS **13th consecutive** (legs 143–154 band; mid-band, below 154's era-high 51/46/39/37).
- Zenylog: 12 rows **+255z** — fleet **8,930 → 9,185** (+255, 13th straight positive; 25 validated windows 104–155).
- Seed rebased flat persona-keyed dict, assert 29 / **9,185**.
- PM14 (g01m02) **1,139z unchanged** — knife purchase FAIL **15th** (needs 1,250z item 1204; purchaser-pooling still awaiting Otto).
- Decide errors **1.27%** (56/4,413, error-field split) — inside the TD-wave band (154: 1.55%).
- Login-wave TRANSPORT DOWN: **29 one-shot recoveries, `exhausted: False`** — **7th leg (149–155)** of the named signature; all agents back online by 20:46.
- Receipt `swing_conversion`: 273 attacks authored → 173 swings → 152 damage events → 2,460 damage → **34 kill credits** across 29 agents.

## Readout gotcha (new, recorded)

`picklog.time` is DATETIME — a bare time-only string (`time >= '19:00'`) silently returns **0 rows** (no error); the window filter must use full `'YYYY-MM-DD HH:MM:SS'`. First readout attempt returned empty picklog/zenylog and nearly mis-read the window as zero-activity; DESCRIBE + cumulative GROUP BY (1,226 M / 888 P / 787 L / 803 S total across all legs) confirmed the table healthy and the filter form was corrected.

## Comparisons (bounded to legs 143–154)

- Picklog band legs 143–154: 22/20/18 → 51/46/39/37; leg-155 27/23/9/23 sits mid-band. L=9 lowest of the band since L was re-framed as monster pick/drop (log.cpp:79, mob.cpp:2587) — activity only, never claimed as same-item chain.
- Fleet chain: 8,148 (151) → 8,322 (152) → 8,618 (153) → 8,930 (154) → **9,185 (155)**.
- Decide chain (TD-wave band): 1.55% (154) → **1.27% (155)**.

## Named-next

- Knife purchase FAIL 15th — PM14's sell arm did not convert this window (zeny flat 1,139). Purchaser-pooling resolution awaits Otto.
- :8091 login-wave inspection still awaits Otto (read-only probes only); signature now 7 legs (149–155), one-shot recoveries, no flapping.
- Main-lane leg-38 slice (a) runtime re-roll in flight — untouched by this leg.
