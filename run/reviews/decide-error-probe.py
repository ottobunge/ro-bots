"""Decide-error probe (leg-139 named-next): live, read-only decide-rate probe.

Background: legs 137-139 show a stable ~1% decide-error class, all
`PlayingBackendError: real inference request failed`, p50 ~15.0s -- exactly the
`make_private_decision` default deadline (src/robots/adapters/playing_backends.py,
timeout=15.0, wired at src/robots/playing.py:204). This probe fires
production-shape decides (real traced payload from the leg-139 window, model
overridden to "clef-flash" as PlayingDecision.decide does) at heavengraph
:8091 and measures the failure rate + latency distribution.

Phase A: 20 sequential probes, ~15s apart (~5 min), idle backend.
Phase B: one 8-way concurrent wave (fleet decide-tick proxy).

The measurement timeout is 60s so slow-but-completing calls report their TRUE
server latency; each row also records would_timeout_at_15s. Read-only: decide
is a pure inference endpoint; nothing on the server is mutated or restarted.

Usage: python3 decide-error-probe.py [results.jsonl]
"""

import json
import sys
import threading
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

URL = "http://192.168.1.156:8091/v1/systemone"
BODY = Path(__file__).resolve().parent / "decide-error-probe-payload.json"
MEASURE_TIMEOUT = 60.0
DEADLINE_S = 15.0  # production make_private_decision default
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/decide_probe_results.jsonl")


def probe_once(tag):
    payload = json.loads(BODY.read_text())
    payload["model"] = "clef-flash"
    data = json.dumps(payload).encode()
    req = urllib.request.Request(
        URL, data=data, headers={"Content-Type": "application/json"}, method="POST"
    )
    t0 = time.monotonic()
    rec = {"tag": tag, "t": datetime.now(timezone.utc).isoformat()}
    try:
        with urllib.request.urlopen(req, timeout=MEASURE_TIMEOUT) as resp:
            body = json.loads(resp.read())
            rec["status"] = resp.status
            rec["ok"] = isinstance(body, dict) and "answers" in body
            rec["answers"] = len(body.get("answers", {})) if isinstance(body, dict) else 0
    except Exception as exc:  # noqa: BLE001 - probe classifies everything
        rec["status"] = None
        rec["ok"] = False
        rec["error"] = f"{type(exc).__name__}: {exc}"
    rec["latency_s"] = round(time.monotonic() - t0, 3)
    rec["would_timeout_at_15s"] = rec["latency_s"] >= DEADLINE_S
    with OUT.open("a") as fh:
        fh.write(json.dumps(rec) + "\n")
    return rec


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    for i in range(20):
        rec = probe_once(f"A{i:02d}")
        rows.append(rec)
        print(json.dumps(rec), flush=True)
        if i < 19:
            time.sleep(15.0)

    # Phase B: one 8-way concurrent wave
    barrier = threading.Barrier(8)
    results = []

    def burst(n):
        barrier.wait()
        results.append(probe_once(f"B{n:02d}"))

    threads = [threading.Thread(target=burst, args=(n,)) for n in range(8)]
    for th in threads:
        th.start()
    for th in threads:
        th.join()
    rows.extend(results)
    for rec in sorted(results, key=lambda r: r["latency_s"], reverse=True):
        print(json.dumps(rec), flush=True)

    a = [r for r in rows if r["tag"].startswith("A")]
    b = [r for r in rows if r["tag"].startswith("B")]
    lat = sorted(r["latency_s"] for r in a)
    print(json.dumps({
        "summary_phaseA": {
            "n": len(a),
            "ok": sum(1 for r in a if r["ok"]),
            "would_timeout_15s": sum(1 for r in a if r["would_timeout_at_15s"]),
            "latency_p50_s": lat[len(lat) // 2],
            "latency_max_s": lat[-1],
        },
        "summary_phaseB": {
            "n": len(b),
            "ok": sum(1 for r in b if r["ok"]),
            "would_timeout_15s": sum(1 for r in b if r["would_timeout_at_15s"]),
            "latencies_s": sorted(r["latency_s"] for r in b),
        },
    }), flush=True)


if __name__ == "__main__":
    main()
