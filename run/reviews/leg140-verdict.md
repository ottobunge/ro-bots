# LEG-140 VERDICT — 2/5 (jitter NOT validated; close-write broken by launch defect)

Window: Sun 2026-11-29 20:00-21:30 Madrid (19:00-20:30 UTC), all 29 personas, main `0528b423`
(decide-tick jitter). Launch 19:39:45, preflight green (DECIDE-OK 0.48 s, :8092 200), pre-window
DB fleet 5,542 exact / PM14 1,111z.

## RECEIPT LOST — close-write streak broken at 17 (LAUNCH DEFECT, coordinator's)

The unit SIGTERMed at 21:29:45 (`RuntimeMaxSec 6600` from 19:39:45) — 15 s BEFORE the 21:30
close instant — and the runner's own `--duration 6300` had already ended its main loop at
21:24:45. Root cause: the coordinator carried leg-139's duration numbers instead of computing
the LAUNCH-TIMING LAW values for the actual launch instant:
`--duration = close - launch + 300` (here 6900) and `RuntimeMaxSec = duration + 300` (7200).
No receipt-140 was written; the 16-leg close-write streak ends. Readout below is reconstructed
from traces + DB + log (leg-37 pattern), window-scoped 19:00-20:30 UTC.
Reader: `.work/leg140_readout.py` (trace method; exp = swing_observation 0x00B0 exp events,
parameter 1 = SP_BASEEXP / 2 = SP_JOBEXP per rathena/src/map/map.hpp:499, delta last-first —
the values are cumulative snapshots, NOT deltas).

## BARS

1. **Decide-jitter headline: FAIL — error share 1.20%** (bar <0.5%; fix-miss band <2%).
   4,264 window decide_response rows, 51 with `error` = "real inference request failed"
   (the leg-137-era backend class, p50 ~15 s). Trend now 1.01% → 1.03% → **1.20%** — the
   jitter fix is LIVE in the decide path (traceback shows `decide_jitter.py:116`) but did not
   reduce the class. Next signature: the sync source is NOT (only) public-chat bursts — the
   heartbeat lane (30-75 s) + merchant-trip arrival bursts remain candidate synchronizers;
   the receipt-side fleet admission tap is lost with the receipt. NAMED-NEXT: re-run the
   decide-error probe against the live jitter build and instrument per-source admission
   (chat-held vs heartbeat vs pump-minted) before any second fix.
2. **Kills: NOT BARRED (receipt ledger lost; exp mass thin)** — 17 killer personas, fleet
   base-exp DELTA 123 (job 68) ≈ 8 Poring-equivalents (base/15, job/22.5 = 3.0). Past "kills
   55/56" figures came from the lost receipt-side ledger with unverified unit equality to
   exp deltas; regardless, 123 base exp is far under any prior window's combat mass.
3. **BOTH-ARM: PASS — 19 attackers / 16 sellers** (bar ≥15/≥10). 248 window Attack actions;
   20 in-window zenylog sell rows across 16 distinct chars.
4. **Close-write: FAIL (streak ends at 16)** — see launch defect above.
5. **Knife: FAIL — PM14 1,116z** (+5 passive; 134 short of the 1,250z item 1204; no purchase
   row). Purchaser-pooling question stays with Otto.

## ECONOMY HEADLINE — best sell haul ever

Fleet zeny 5,542 → **5,971 (+429)** — largest single-window gain in the population lane
(prior: +317/+321/+286). 20 sell rows / 16 sellers. The merchant-drive pulled agents off
combat this window (sell arms admitted throughout the log; dealer-ring + pending_walk holds
as before) — economy and combat traded places; transport churn 29 events (all rebuilt, drip
frozen after 20:39), online floor 28/29 at every sample.

## ACTIONS

- Seed rebased to the full per-char DB readback at this commit.
- Next leg (141) launches with the corrected duration law; close-write restarts its streak.
- Jitter: fix kept (spreading chat bursts is correct regardless) but NOT validated; the
  decide-error probe rerun with per-source admission instrumentation is the next slice.
