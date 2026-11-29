# Decide-error probe — leg-139 named-next verdict

**VERDICT: (b) load-admission-side.** The ~1% `PlayingBackendError: real inference request failed`
class is **not ambient and not server degradation**: it is the fixed **15.0 s client-side decide
deadline** (`make_private_decision(timeout=15.0)`, `src/robots/adapters/playing_backends.py:123`,
wired at `src/robots/playing.py:204`) cutting off the tail of a **server-side FIFO decide queue**
during fleet-synchronized decide ticks (~0.76 s/request of service time measured live). Idle backend
failure rate today: **0/20 sequential + 0/8 concurrent** at 0.84–1.00 s p50. Recommendation:
**keep the 15 s bar and add admission-side decide-tick jitter (client-side, trivial seam, no server
touch)**; if unfixed it remains a self-healing ~1% with immediate retry — safe to keep watching, and
Otto's :8091 server needs nothing.

## 1. The trend (extracted from decide_request/decide_response trace pairs)

| leg | window (UTC) | decide calls | errors | share | TRUE ok p50 | err p50 (min–max) |
|---|---|---|---|---|---|---|
| leg-137 | 2026-11-27 08:00–09:31 | 3,983 | 24 | 0.60% | 0.99 s | 15.03 s (15.01–15.09) |
| leg-138 | 2026-11-28 19:00–20:31 | 4,240 | 43 | 1.01% | 1.16 s | 15.06 s (15.01–15.36) |
| leg-139 | 2026-11-29 08:00–09:31 | 4,289 | 44 | 1.03% | 1.17 s | 15.02 s (15.01–15.31) |

All 111 error rows are the identical class: `PlayingBackendError: real inference request failed
(details redacted)`. Full row-level extraction (persona, bot, latency, request bytes, goal, map,
minute-into-window, retry gap): `run/reviews/decide-error-rows.json`.

## 2. Failure characterization

**Fixed-deadline signature, not server errors.** Error latencies cluster at 15.01–15.36 s across all
three legs (p50 15.02 s) while true successes are 1.17 s p50 — that is exactly the
`make_private_decision` default `timeout=15.0` (introduced leg-107 as a stall bound) surfacing via
`httpx.HTTPError -> PlayingBackendError` in `playing_backends._post`. Zero 5xx/overflow-shaped
failures; the request path never saw a rejected payload.

**Content-independent.** Errored requests are shape-identical to successes — leg-139: err req bytes
p50 5,819 (~1,455 tok est) vs ok 6,049 (~1,512 tok); err max 8,096 < ok max 8,896 (errors are
slightly *smaller*). Goal mix of errors (farm_item 84.1%) *under*-represents the window mix (91.3%).
24 distinct bots/personas in leg-139, 23 in leg-138, 1–3 errors each — no bad actor, no long-context
class.

**Bursty, shared-backend episodes.** Errors arrive in multi-persona bursts 6–14 s apart, not
uniformly. leg-139 episodes: min 1.5–9.1 (23 errors — the login burst, all 29 booting), 16.9–19.8
(6), 27.8–28.6 (10), single at 46.9. leg-138 episodes: 7.8–12.6 (19), 14.3–17.5 (7), 20.1–21.7 (2),
36.3–39.1 (13), 56.4, 71.6. In-flight decide depth at error moments: p50 11 (leg-139) / 9 (leg-138)
vs p50 1 at ok moments. **Slow-but-survived calls co-locate with the episodes: 35/36 leg-139 and
12/13 leg-138 ok calls with latency >= 13 s fall inside the error episodes** — the same stall serves
13–14.9 s successes and >15 s casualties. Ok latency tail under load: p99 12.8 s, max 14.84 s
(leg-139) — the fleet runs right up against the deadline.

**Retry is immediate and self-healing.** After a failed decide the persona re-decides within seconds
(retry gap p50 0.0 min, max 1.0 min in both legs); no capped-class fallout (capped 0), both
post-trend legs still passed their bars.

## 3. Live probe (read-only, 2026-11-29 09:45–09:50 UTC, idle backend)

Script: `run/reviews/decide-error-probe.py` (real traced leg-139 payload,
`run/reviews/decide-error-probe-payload.json`, model overridden to `clef-flash` as production does;
60 s measurement ceiling so slow calls report TRUE latency; per-row records
`decide-error-probe-results.jsonl`).

- **Phase A — 20 sequential real-shape decides over ~5 min: 20/20 OK, 0 failures**, latency
  0.837–1.003 s, p50 0.937 s. Idle failure rate = 0%.
- **Phase B — one 8-way concurrent wave: 8/8 OK, 0 failures**, but latencies spread linearly
  0.784 → 6.101 s: **inter-position delta ≈ 0.76 s/request, a pure FIFO server queue.**
- Extrapolation: a fully synchronized 29-agent decide tick queues ~29 deep → slowest ≈
  **22.1 s > the 15.0 s deadline** — the queue tail dies exactly as the traces show (bursts of
  10–23 errors when ticks align; ~1% overall because ticks are usually partially staggered).

The November 17–24 period (10–30% hourly error shares, same class) was a genuinely degraded,
much heavier regime and is not today's question: the backend now answers idle probes at 0.94 s with
zero errors, so no server-side degradation is currently indicated.

## 4. Recommendation

**(b) load-admission-side — the seam is named:** the fixed per-request deadline
`make_private_decision(timeout=15.0)` (`playing_backends.py:123`, wired `playing.py:204`) combined
with fleet-synchronized decide admission. Server (:8091) is healthy when idle — **no Otto action
needed, never a restart**.

Named fix, client-side and trivial: **jitter/stagger the population decide ticks** (per-persona
phase offset of the decide scheduler) so the fleet never queues 29 deep; alternatively raise the
deadline to ~25 s, which merely converts timeouts into longer waits (queue math unchanged) and is
inferior. Given failed decides already retry within seconds and cost nothing functional (capped 0,
bars passed), **raising no bar and keep-watching is also defensible** — the decisive measurement
would be correlating per-tick queue depth with error occurrence next leg. Per the engagement law:
no production change landed in this slice; if the jitter is wanted, TDD it on a branch, never merge
without Otto's call.

— probe slice, leg-139 named-next, 2026-11-29
