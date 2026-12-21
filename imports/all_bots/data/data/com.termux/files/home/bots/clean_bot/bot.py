import json, os, time, urllib.parse, urllib.request

TOKEN = os.environ.get("BOT_TOKEN", "").strip()
if not TOKEN:
    raise SystemExit("Set BOT_TOKEN first")

API = f"https://api.telegram.org/bot{TOKEN}"

def req(method, params=None):
    url = f"{API}/{method}"
    data = None
    headers = {}
    if params is not None:
        if method == "sendMessage" and isinstance(params.get("reply_markup"), dict):
            data = json.dumps(params).encode("utf-8")
            headers["Content-Type"] = "application/json"
        else:
            url += "?" + urllib.parse.urlencode(params)
    r = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(r, timeout=15) as resp:
        return json.loads(resp.read().decode())

MENU_KEYBOARD = {
    "inline_keyboard": [
        [{"text": "المساعدة /help", "callback_data": "help"}, {"text": "كويز /quiz", "callback_data": "quiz"}],
        [{"text": "حالة البوت", "callback_data": "status"}]
    ]
}

def send_msg(chat_id, text, markup=None):
    payload = {"chat_id": chat_id, "text": text}
    if markup:
        payload["reply_markup"] = markup
    req("sendMessage", payload)

offset = 0
print("Bot hub started...")
while True:
    try:
        data = req("getUpdates", {"offset": offset, "timeout": 5})
        for upd in data.get("result", []):
            offset = upd["update_id"] + 1
            if "callback_query" in upd:
                cq = upd["callback_query"]
                cid = cq["message"]["chat"]["id"]
                action = cq.get("data", "")
                if action == "help":
                    send_msg(cid, "الأوامر:\n/start - البداية\n/menu - القائمة\n/quiz - سؤال برمجي\n/help - المساعدة")
                elif action == "quiz":
                    send_msg(cid, "سؤال: ما وظيفة dict.get() في بايثون؟\nأ) حذف مفتاح\nب) إرجاع قيمة أو None بأمان")
                else:
                    send_msg(cid, "البوت يعمل بشكل طبيعي.")
                req("answerCallbackQuery", {"callback_query_id": cq["id"]})
                continue

            msg = upd.get("message") or upd.get("edited_message")
            if not msg:
                continue
            cid = msg["chat"]["id"]
            text = (msg.get("text") or "").strip()
            if text == "/start":
                send_msg(cid, "أهلاً بك في mohamed_cyber_hub_bot. اختر من القائمة:", MENU_KEYBOARD)
            elif text == "/menu":
                send_msg(cid, "القائمة الرئيسية:", MENU_KEYBOARD)
            elif text == "/help":
                send_msg(cid, "الأوامر:\n/start - البداية\n/menu - القائمة\n/quiz - سؤال برمجي\n/help - المساعدة")
            elif text == "/quiz":
                send_msg(cid, "سؤال: ما وظيفة dict.get() في بايثون؟\nأ) حذف مفتاح\nب) إرجاع قيمة أو None بأمان")
            else:
                send_msg(cid, f"تم استلام رسالتك: {text}\nاكتب /menu لعرض الأوامر.")
    except Exception as e:
        print("Error:", e)
        time.sleep(3)
