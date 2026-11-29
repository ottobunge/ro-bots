# Leg-139 verdict — Sun 2026-11-29, window 09:00-10:30 CET (schedule [[6,9.0,10.5]] all 29)

**Overall: 3/5 bars PASS — the 1,250z knife leg did NOT land: PoringMuffin14 closed at 1,111z (+39; 139z short) and no purchase leg fired (zenylog S-only again), and kill_credits missed the 56 floor by ONE (55).** Everything else held: the lease stayed honest (release(timeout) 0 again), the economy reconciled to the zenny exact, the receipt close-write streak reached 16, and the decide error share stayed under 2% — but it repeated >= 1% for the THIRD consecutive leg (0.64% -> 1.01% -> 1.03%), which fires leg-138's named-next condition: pull the PlayingBackendError tail into a probe before the next leg launches.

Base: main `a142e902` (schedule leg-139: the knife leg). Launch child handled preflight+launch: `leg139-runner` systemd-run --user unit started 08:44:38 CET, dur 6300 s (RuntimeMaxSec n/a, drain included), agents idle until the CLOCK hit 9.0. Log t=0 printed all 29 personas, `CLOCK: (6, 8.733)`, `SCHED:` all-29 mapping.

## Mid-window

- 09:01-09:16: window open on schedule, trip legs and decides accumulating (t=1885 sample: online=1, decides 23-26 per agent).
- 09:32 mid DB read (sidecar mariadb, read-only): fleet 5,256 -> **5,364 (+108)**, zenylog S-only 10 rows / 8+ sellers; PoringMuffin14 **1,098z** (+26; 152 short) — knife bar already looking out of reach at the midpoint pace.
- Transport transients 29 `TRANSPORT DOWN` lines fleet-wide (the documented ~1/agent login-burst keepalive transient), 0 disconnects.

## Close

- Receipt written **10:30:21.659 CET while `leg139-runner` was still active** (journal stop line 10:30:25, "Consumed 35min 52.7s CPU over 1h 45min 47s wall") — **close-write 16th consecutive** (streak 124 -> ... -> 138 -> 139), receipt kill-safety law held: unit self-drained, Result=success, ExecMainStatus=0, never killed.
- DONE line: `steps 20767, errors 0`. Receipt figure: **steps 20,767, step_errors 0**, 209 samples — receipt == DONE this leg (no extra drain steps, unlike 138's +2,163).
- offline at close: 0/29 (`offline_agents: []`), online_max 29; rx_error 0, dispatch_errors 0, transport_recovery exhausted false for all 29.
- Close DB double-read: fleet **5,256 -> 5,542 (+286)**; windowed zenylog (UTC-stamped, 08:00 -> 09:31 UTC): **S 21 rows / 15 seller chars / +286z — S-sum = fleet delta EXACT reconciliation** (no non-S zenylog rows in window: no purchase leg, zenylog S-only for the third leg running). picklog windowed **M 51 / P 46 / L 46 / S 40** (vs 138's 47/42/29/38 — all up, consistent with the full 90-min window).

## Bars

| # | Bar | Result | Verdict |
| --- | --- | --- | --- |
| 1 | knife purchase fired OR PoringMuffin14 >= 1,250z at close | PM14 **1,111z** (+39 this leg; 139z short of 1,250), inventory wears nameid 1201 (equip=2), NO 1204, **zero non-S zenylog rows** (no purchase leg) | **FAIL** |
| 2 | kills vs 56 floor | kill_credits **55**, 14 killers (top: zeny_hunter 9, rince_ko 8, PoringMuffin14 8, sora_sama 7, KafraMuffin52 6); base exp +229 / job +100 | **FAIL by 1** |
| 3 | BOTH-ARM attackers >= 15 AND sellers >= 10 | attackers **17/29** (8 with >= 15 authored; attacks authored 378, damage events 252, damage 5,188), sellers **15/29** (21 S rows) | **PASS** (17 >= 15, 15 >= 10; both counts DOWN from 138's 25/20 — see watch) |
| 4 | receipt close-write 16th consecutive | landed 10:30:21.659 with unit active (stop 10:30:25) | **PASS** |
| 5 | decide error share < 2% with capped class 0 | 4,289 windowed decide_response rows, **44 = 1.03%** (all `PlayingBackendError: real inference request failed`, p50 15.02 s), **capped 0**; TRUE success p50 1.17 s / p90 4.39 s | **PASS** (but third leg >= 1% — trend confirmed, probe named-next) |

## Swing-lease + combat readout

- **Lease stays honest:** traced taps release **swing 198 / intent 281 / map 16 / rest 0 / timeout 0** — release(timeout) zero again, travel never starved past the 10 s horizon; hold(combat_approach) 2, backoff 2 (traced). 198 of 270 swings landed through a held lease.
- **Churn engine stays off:** traced attack_refused **301 -> 25** rows; receipt attack_refusal census **200** with pending_walk **94** (138: 157) — and the new top skipper is `target_species_skipped_expless` **678** traced (agents decline expless targets before authoring), which is also the likely cause of the attacker-count drop (25 -> 17) and authored-attacks drop (491 -> 378). Kill floor missed by 1 in the same window the skipper dominates: the skip gate and the floor now interact — worth one look before re-briefing the floor.
- Unattributed exp events **18 — flat vs 138's 18** -> attribution gap did NOT grow; per the brief, no attribution re-run.

## Economy

- Fleet 5,256 -> **5,542 (+286)**, S-only, 21 rows / 15 sellers, exact reconciliation; top sellers: zeny_hunter 82z, rince_ko 61z, PoringMuffin14 39z.
- **PoringMuffin14: 1,072 -> 1,111 (+39)** — third consecutive seller-leg but the smallest step yet (55 -> 39); at this pace the 1,250z knife is ~3 legs out, not 1-2. Purchaser-pooling stays flagged for Otto: still S-only zenylog (no spend row ever observed).

## Watch items

- **Knife:** +39z -> 1,111z, 139z short; no purchase row (S-only zenylog, third leg). The zeny slope (55 -> 39) and the absent buy leg both argue the knife needs a fix slice (sell volume or purchase authoring), not another passive leg.
- **Decide error share 0.64% -> 1.01% -> 1.03%, same single class, capped 0** — trend now confirmed at three legs; leg-138's named-next condition FIRES: probe the PlayingBackendError tail before the next leg launches.
- **Chat share back under control:** chat_sent **129** (138: 196), max per agent **9** (PipinWalker) — no agent over the 10/leg flag.
- Merchant drive: npc_stage contact in 4 samples, warp crossings max 4, zero merchant retry taps, trips landed (sells exact).
- Transport: 29 transient keepalive lines, 0 disconnects, exhausted false forall 29.

## Named-next

**The knife leg did not land — do not simply re-run it.** (1) Decide health probe FIRST (fires at third >= 1% leg): pull the 44 PlayingBackendError rows' request tails into a probe before the next leg launches. (2) Re-examine the expless-target skipper vs the kill floor (55 vs 56; 678 skips traced) — either the floor is re-stated for the skipper's precision or the skip gate needs an expless-tolerance edge. (3) Knife: PM14 at 1,111z (+39/leg, slowing) — a purchase-authoring slice (or a sell-volume top-up decision for Otto) is now cheaper than waiting ~3 more passive legs; purchaser-pooling stays flagged until a buy leg fires.

## Artifacts

- Receipt: `run/plain_host_receipts/population-receipt-139-1795938282.json` (written 10:30:21.659 CET, unit active; 20,767 steps / 0 step_errors; 209 samples)
- Runner log: `/tmp/population_leg139.log` (DONE 20,767 steps, 0 errors)
- Pre/mid/close DB reads: `/tmp/mid139.sql` + `/tmp/leg139_mid.txt`, `/tmp/close139.sql` + `/tmp/leg139_close.txt` (uncommitted, /tmp only — no secrets; db-root secret read inside the container only)
- Census: `/tmp/leg139_census.json` (windowed traces 2026-11-29T08:00 -> 09:31 UTC, 29 personas)
