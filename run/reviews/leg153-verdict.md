# Leg-153 verdict (2026-12-07, window 20:00–21:30 Madrid / 19:00–20:30 UTC)

**3/3.** Receipt `run/plain_host_receipts/population-receipt-153-1796665463.json` — self-written at close (clean drain), close-write **29th consecutive**. Launch 18:44:16 (launch-now law, 76 min before window open), dur 10244 s / RuntimeMaxSec 10544 (computed-duration law held). Steps 34,971, step errors 0, offline_agents []. Fleet 29/29 online through the window; decisions 3,800+ in the runner samples.

## Bars

- **Picklog activity 11th consecutive PASS** (single [19:00, 20:30) UTC interval): **M 40 / P 33 / L 22 / S 32** — P>0 AND S>0. Comparisons bounded to legs 143–152 (147: 37/23/28, 148: 38/29/20, 149: 30/24/30, 150: 22/19/20, 151: 42/29/27, 152: 37/32/25); leg-138 (47M/42P, 38 S) stays the historical ceiling. No same-item-chain claim.
- **Fleet sustained 11th straight positive window**: 8,322 → **8,618 (+296)**, exactly the zenylog sum (18 sale rows, 296z moved). Seed rebased to the flat persona-keyed dict **8,618** (`/tmp/seed153.sql`/`.tsv`, assert len==29 AND total==8618).
- **Close-write 29th** confirmed above.
- **Knife watch FAIL 13th**: PoringMuffin14 static at 1,123z (127 short of the 1,250z item 1204). Purchaser-pooling remains awaiting Otto.

## Secondary lanes

- **Decide errors 1.13%** (4,508 attempts: 4,457 ok / 51 err, split on the error field, single window interval). Within the recent band (0.53–3.04%); not read against the closed stall-wave lane.
- **Login-wave TRANSPORT DOWN = 29, now a 5-leg signature (149–153)**: one `NativeTelemetryUnavailableError` keepalive drop per agent at window-open login, receipt `transport_recovery` shows 29/29 entries each with attempts 3–15 and `exhausted: False` (all one-shot recovered, no flapping). Strengthening Otto's pending :8091 inspection case; read-only probes only.
- **Combat (receipt swing_conversion_v1, 17:44→20:30 UTC)**: 395 attacks authored → 254 swings sent → 4,586 damage → 50 kill credits → +280 base exp. Trace attack actions 282. Attack→swing conversion healthy; kill credits and exp reconcile with the picklog M activity (no unique-combination claim).
- Sale activity: 18 zenylog rows (+296z) — sustained economy, consistent with the 11th consecutive fleet gain.

## Wording discipline

No "era-best"/"record" language. Aggregates reported as activity, not chains. The L-row count (22) is reported as activity; the main-lane leg-152 correction's L-semantics caveat stands unrelitigated.

## Windows roster

23 validated windows across 12 days (legs 104–153).
