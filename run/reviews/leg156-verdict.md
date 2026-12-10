# LEG-156 VERDICT — picklog activity 14th consecutive; fleet +182 (Thu evening)

**3/3 PASS.** Window Thu 2026-12-10 20:00–21:30 Madrid (`[[3,20.0,21.5]]`, `weekday()=3` verified live at staging).
Launch-now 18:48:20 (~72 min early), dur=10000 / RuntimeMaxSec=10300, unit `leg156-runner`,
invocation `2e4d449a49824b07a03d51c2797b309e`. No reboot confound (next Monday reboot Dec 14).

## Bars
1. **Picklog activity: PASS — 14th consecutive** (143–156). Window [2026-12-10 19:00–20:30 UTC,
   FULL DATETIME bounds per the leg-155 gotcha]: **31 M / 26 P / 12 L / 26 S** — P>0 AND S>0.
   Mid-band vs legs 143–155 (155: 27/23/9/23; era-high 154: 51/46/39/37).
2. **Close-write receipt: PASS — 32nd consecutive.** `population-receipt-156-1796924904.json`
   self-written at close; steps **30,919**, step_errors **0**.
   **CAVEAT (new): `offline_agents: ['pop_0069_g01m00']`** — SoraSama22 flapped through the
   window: 21 transport-down lines (15 sample positions 176→317 of 318), each a scheduled
   rebuild; online 172 consecutive samples (the whole window mid-span), final drop near close
   did not recover before the receipt snapshot. Close-order artifact, not a runner crash.
3. **Fleet: PASS — +182 (14th straight positive; 26 windows 104–156).** zenylog 13 rows,
   +182z; fleet 9,185 → **9,367**. Seed rebased from full per-char readback (29 chars,
   total asserted 9,367), flat persona-keyed dict.

## Auxiliary
- **Decide**: window rows 4,759, errors 92 = **1.93%** — in the TD-wave band (152 3.04%,
  147 1.79%, 154 1.55%, 155 1.27%).
- **Login-wave TRANSPORT DOWN: 8th leg (149–156)** — window-open one-shot keepalive drops,
  all recovered mid-window (29/29 online by 21:17); g01m00's repeat-flap (15 events) is a
  sub-signature to watch, not counted against decide-%.
- **Knife watch: FAIL 16th** — PM14 (g01m02) flat **1,139z** vs 1,250z item 1204 (111z short);
  purchaser-pooling still awaiting Otto.
- Pre-window checks 19:17/19:47: all 29 idle 0/0/None, 0 TD, 0 errors; mid-window
  20:17 28/29 & 1,008 dec & 26 TD; 20:47 28/29 & 2,527 dec; 21:17 29/29 & 3,950 dec.

## Frontier
Next: leg-157 Fri evening `[[4,20.0,21.5]]`, band 19:40–19:55; seed baseline 9,367;
bars picklog 15th / close-write 33rd / knife watch. Weekly Monday reboot Dec 14 (leg-158 era).
