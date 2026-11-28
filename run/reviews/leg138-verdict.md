# Leg-138 verdict — Sat 2026-11-28, window 20:00-21:30 CET (schedule [[5,20.0,21.5]] all 29)

**Overall: 5/5 bars PASS — the swing-lease fix (leg-137 named-next, merged as bc51fd37) VALIDATED live.** Displacement now converts to swings instead of churning: traced refusals halved (572 -> 301), the pw census dropped 20%, swings rose 28%, the economy reconciled to the zenny exact, and every gate the fix targets moved the right way.

Base: main `bc51fd37` (merge "swing-lease (leg-137 named-next)"). Shepherding was a RECOVERY: the original leg-138 shepherd (deleg_187686c2 task-1) wedged — its transcript went silent at 14:29 inside a sleep-poll tool call and never reached its 19:32 wake, so the 20:00 window opened with NO runner. This shepherd launched at 20:06:22; the evidence window is therefore shortened (launch 20:06:22 -> close 21:30 = 83.6 min of runner life vs the standard 90). All window bars are PRO-RATED by ~75/90 as briefed and the pro-rating is stated per bar.

## Preflight + launch

- PREFLIGHT PASS: no stale runner, worldfeed 8402 free, schedule-leg138.json runner-shaped (29 personas x [[5, 20.0, 21.5]]), seed fleet **4,935z exact** (29 persona rows; the 2 zero-z FX fixture rows parse separately), HEAD = bc51fd37, tree clean.
- Decide probe (law): **DECIDE-OK 0.50 s warm, answers=10** on `http://192.168.1.156:8091/v1/systemone` (<3 s bar). :8091/:8092 /health 200 verified upstream at 20:05.
- Pre-window DB double-read via sidecar mariadb: fleet **4,935** exact.
- Launch **20:06:22 CET** (recovery, no band — the window was already open): `systemd-run --user --unit=leg138-runner` `RuntimeMaxSec=5918` (= dur 5618 + 300; dur = close 21:30 - 20:06:22 + 600 drain). Log within 75 s: all 29 personas rostered, `CLOCK: (5, 20.1)`, all 29 sched True, 15 playing groups `((5, 20.0, 21.5),)`, configured True. Agents logged in immediately (window open at launch).

## Mid-window

- 20:12: 28/29 online, 430 decides; 20:27: **29/29**, no zero-decide agents. 26-35 `TRANSPORT DOWN` lines fleet-wide, all `NativeTelemetryUnavailableError: native keepalive send failed` — the documented ~1/agent login-burst transient; every agent recovered (receipt transport_recovery: attempts 3-16, **exhausted: false for all 29**).
- Mid-window probe (20:42, windowed traces): 29/29 active, 10,498 actions, 287 loots, 196 chats; mid DB read **5,050z (+115)** — sell verdict ~45 min before close.
- 21:02-21:25: 28-29/29 online, decides 2,870 -> 3,979, pickups 35 dispatched.

## Close

- Receipt written **21:31:12 CET while `leg138-runner` was still active** (ceiling 21:45:40) — receipt kill-safety law held, **close-write 15th consecutive** (streak 124 -> 137 -> 138).
- DONE line: `steps 16330, errors 0`. Receipt figure: **steps 14,167, step_errors 0**, 165 samples — the post-close drain advanced the runner counter by 2,163 steps; per the forensics law the receipt figure is the window figure.
- Unit drained and terminated ITSELF (inactive by 21:41:29, before RuntimeMaxSec; Result=success, exit 0). Never killed.
- offline at close: 0/29. rx_error 0, dispatch_errors 0 fleet-wide.
- Close DB double-read: fleet **4,935 -> 5,256 (+321)**; windowed zenylog (UTC-stamped, 19:00 -> 20:31 UTC): **S 30 rows / 20 seller chars / +321z — S-sum 321 = fleet delta exact reconciliation** (all of this leg's zeny gain is sells; no other zenylog types in window). picklog windowed **M 47 / P 42 / L 29 / S 38** (vs leg-137 windowed M 55 / P 43 / L 33 / S 44: -8 / -1 / -4 / -6, consistent with the shorter window).

## Bars (pro-rated ~75/90 = x0.83 as briefed)

| # | Bar | Pro-rated bar | Result | Verdict |
| --- | --- | --- | --- | --- |
| 1 | traced pending_walk refusals < 300 (leg-137: 151 pw of 572 traced) | < 250 | **157** pw of **301** traced attack_refused (52.2%; leg-137: 151 of 572 = 26%) | **PASS** (also under the un-pro-rated 300) |
| 2 | swings >= 330 (leg-137: 263) | >= 275 | swings_sent **336** (+28% vs 263) | **PASS** (above even the full-window 330 floor) |
| 3 | kills vs 56 floor | >= 47 | kill_credits **56**, 20 killers (top: g01m02 10, g02m01 7, g02m02 6) | **PASS** (full 56 floor met in the shortened window) |
| 4 | BOTH-ARM attackers >= 15 AND sellers >= 10 | unchanged | attackers **25/29** (9 with >= 15 authored; attacks authored 491, damage events 300, damage 5,908), sellers **20/29** | **PASS** (leg-137: 27/29 + 20/29) |
| 5 | receipt close-write 15th consecutive | unchanged | landed 21:31:12 with unit active | **PASS** |

## Swing-lease readout (why the leg exists — the fix verdict)

- **The lease holds and converts.** Traced taps: `swing_lease_hold(combat_approach)` 1; releases **swing 249 / intent 287 / map 17 / rest 1 / timeout 0**. 249 of 336 swings landed through a held lease; **zero release(timeout) taps — travel was never starved** past the 10 s horizon (lease-timeout honesty holds).
- **Churn engine is off.** The field pump minted the intercept without revoking the live intent (revoke=False): release(intent) 287 closes intents the agent itself dropped. Traced attack_refused **572 -> 301** (-47%); pending_walk census (attribution tool) **2,092 -> 1,664** (-20%); receipt `walk_displaced_for_combat` census **1,846 -> 1,352** (-27%; step 1,055, trip_arrival_confirmation 134, trip_leg 69, stuck_cell_detected 43, direct 27, escalated 19, rerolled 5). Attribution tool traced_sites: pump_swing 100, authored_attack 57; displacement origins: own_approach 797, field_route 326, movement_walk 164, roam_hold 208, other_walk 151.
- **Attribution fix landed: unattributed 117 -> 18** (1.1% of 1,664; classification bar >= 90% met at 98.9%).
- **Throughput confirms:** decides 4,167 at last sample, pickup fleet success 61/63 (agent 42/44), 19 drops credited; base exp +240 / job +108.

## Decide health (error-field split)

4,240 windowed `decide_response` rows across all 29 agents. Capped/error rows: **43 = 1.01%** (all `PlayingBackendError: real inference request failed`, p50 15.06 s; leg-137: 30/4,661 = 0.64%, same single class); **capped class 0 (0.00%)**. TRUE success p50 **1.16 s** (p90 4.61 s). Backend exonerated for every soft number in this window.

## Watch items (not bars)

- **PoringMuffin14 toward the 1,250z knife:** +55z this leg -> **1,072z total; 178z short**. Top sellers this window: rince_ko 56z, PoringMuffin14 55z, zeny_hunter 46z. One or two more legs at this rate lands the knife.
- **Purchaser-pooling stays flagged for Otto:** still no buy leg observed (zenylog S-only in window; no spend rows).
- **Chat share UP:** 196 chat_sent traced (leg-137: 68 PartyChat actions, 1 agent > 10) — watch next leg whether any agent exceeds the >10-per-leg shape.
- Merchant drive: 34 warp crossings; sell-arm retried via `merchant_trip_retry_cooldown` (floor=50, rule=route_distance_scaled) — retries fired but trips landed (sells exact).
- Decide error share 1.01% vs 0.64% (leg-137) — same class, no cap rows; re-check next leg before calling it a trend.

## Named-next

**Bank the validation; next slice: the 1,250z knife leg for PoringMuffin14.** The swing-lease fix is validated on all five bars; no fix-relevant regression is open. Next named work: (1) keep the same schedule shape and verify PoringMuffin14 crosses 1,250z and executes the knife purchase (the purchaser-pooling flag resolves if the buy leg fires); (2) close the residual attribution gap (18 unattributed, 1.1%) only if it grows; (3) if the decide error share repeats >= 1%, pull the PlayingBackendError tail into a probe before the next leg launches.

## Artifacts

- Receipt: `run/plain_host_receipts/population-receipt-138-1795892786.json`
- Attribution: `run/reviews/leg138-pendingwalk-attribution.json` (windowed 2026-11-28T19:00:00 -> 20:31:00 UTC, bucket-origin 19:06:22 UTC, mirroring the leg-137 reproduce line)
- Runner log: `/tmp/population_leg138.log` (DONE 16,330 steps, 0 errors; drain +2,163)
- Pre/mid/close DB reads: `/tmp/leg138_prewindow_chars.txt`, `/tmp/leg138_mid_chars.txt`, `/tmp/leg138_close.txt` (uncommitted, /tmp only — no secrets; db-root secret read inside the container only)
