import sqlite3
import time
from dataclasses import dataclass
import httpx

@dataclass
class PlanLimits:
    name: str
    max_targets: int
    interval_sec: int

PLANS = {
    "free": PlanLimits("Free", max_targets=3, interval_sec=60),
    "pro": PlanLimits("Pro", max_targets=50, interval_sec=10),
}

def init_db(path="storage/metrics.db"):
    conn = sqlite3.connect(path)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS checks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            target TEXT NOT NULL,
            status_code INTEGER,
            latency_ms REAL,
            ok INTEGER,
            checked_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    return conn

def check_target(client: httpx.Client, url: str):
    start = time.perf_counter()
    try:
        r = client.get(url, timeout=10.0)
        latency = (time.perf_counter() - start) * 1000
        return r.status_code, latency, 1 if r.status_code < 400 else 0
    except Exception:
        latency = (time.perf_counter() - start) * 1000
        return 0, latency, 0

def run_monitor(targets: list[str], plan_key: str = "free", notify_fn=None):
    plan = PLANS.get(plan_key, PLANS["free"])
    selected = targets[:plan.max_targets]
    conn = init_db()

    with httpx.Client(follow_redirects=True) as client:
        while True:
            for url in selected:
                code, latency, ok = check_target(client, url)
                conn.execute(
                    "INSERT INTO checks (target, status_code, latency_ms, ok) VALUES (?, ?, ?, ?)",
                    (url, code, round(latency, 2), ok),
                )
                conn.commit()
                if not ok and notify_fn:
                    notify_fn(f"⚠️ Alert: {url} DOWN (code={code}, {latency:.0f}ms)")
            time.sleep(plan.interval_sec)

if __name__ == "__main__":
    urls = ["https://example.com"]
    run_monitor(urls, plan_key="free", notify_fn=print)
