# LEG-141 VERDICT — 2 PASS / 2 FAIL: stagger NOT cleanly judged (cold-backend confound); close-write streak restarted at 17

Window: Mon 2026-11-30 09:00-10:30 Madrid (08:00-09:30 UTC), all 29 personas, main `53aa3b2d`
(heartbeat phase stagger) + `665bff24` (flat seed fix), launch 08:13:55, dur 8465 s computed from
the actual launch instant (the leg-140 launch-defect law's first application — it held). Preflight
green (DECIDE-OK 0.50 s, :8092 200); backends had been restored at 07:48 after heavengraph's weekly
Monday reboot (third consecutive, wiki/log.md).

## BARS

1. **Decide error share: FAIL on the pinned whole-window number — 56/4,289 = 1.31%** (bar <0.5%).
   CONFOUND NAMED: 46 of the 56 errors fired in minutes 0-11 (6.48% band) on the freshly rebooted,
   cache-cold backend; leg-140 ran on a server with days of warm cache. The decay is proven:
   **6.48% (min 0-11) → 0.70% (min 11-30) → 0.18% (min 30-60)** — the warm steady-state is BELOW
   the bar and below every prior leg's whole-window rate (0.64/1.01/1.03/1.20). The stagger is
   therefore NOT invalidated, but it is NOT validated either: this leg cannot separate stagger
   effect from cache-warming. THE CLEAN TEST lands next window on the now-warm server (no reboot
   in between): bar stays <0.5% whole-window.
2. **Close-write: PASS — receipt-141 written at close (17th)**; the computed-duration law
   (dur = close - launch + 300, MaxSec = dur + 300) worked first try. Unit drained cleanly ~10:40.
3. **BOTH-ARM: PASS — 20 attackers (257 attacks) / 16 sellers** (20 in-window zenylog rows,
   ≥15/≥10 met).
4. **Knife: FAIL — PM14 1,123z** (+7 passive; 127 short of 1,250z; zero purchases population-wide,
   P-type zenylog rows 0). Purchaser-pooling question stays with Otto.

## OTHER READINGS

- **Combat stays thin**: 15 killers, fleet base-exp delta 133 (~9 Poring-equivalents) — the same
  merchant-drive-dominance shape as leg-140 (+132 zeny this window vs +429).
- **Transport churn heavier than any prior leg**: every agent rebuilt 5-17 times (~305 attempts,
  `exhausted: False` everywhere — all recovered), 27-28/29 online throughout, `pop_0069_s02`
  offline at close. NOT diagnosed; candidates: the post-reboot server's connection handling, the
  stagger's rebuild-path interaction. Watch next leg; only a collapse (exhausted rebuilds /
  online floor <20) would be a mid-window defect.
- Steps 26,080, step_errors 0.
- Launch morning also caught the seed-format defect (leg-140 rebase had wrapped seed-zeny.json in
  metadata keys; loader wants the flat persona->int map) — fixed and loader-verified `665bff24`.

## ACTIONS

- Seed rebased to the flat per-char readback at this commit (29 chars, 6,103).
- Next window: re-pin the SAME <0.5% whole-window bar on the warm backend — that is the clean
  stagger test. Watch the transport-churn count leg over leg.
- Knife purchase-authoring still awaiting Otto (purchaser-pooling).
