import os
from core.alerts import send_telegram
from core.monitor import run_monitor

TOKEN = os.getenv("TG_BOT_TOKEN", "")
CHAT_ID = os.getenv("TG_CHAT_ID", "")
TARGETS = ["https://example.com"]

def notify(msg: str):
    print(msg)
    send_telegram(TOKEN, CHAT_ID, msg)

run_monitor(TARGETS, plan_key="free", notify_fn=notify)
