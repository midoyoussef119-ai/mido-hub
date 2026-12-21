import os, json, asyncio, threading
from kvsqlite.sync import Client as uu

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(BASE_DIR, "dbs"), exist_ok=True)
db = uu(os.path.join(BASE_DIR, "dbs", "elhakem.ss"), "rshq")

cfg_path = os.path.join(BASE_DIR, "config.json")
CFG = json.load(open(cfg_path, encoding="utf-8")) if os.path.exists(cfg_path) else {}
PRICES = CFG.get("prices", {})
SUDO = int(CFG.get("sudo", 0) or 0)

if not db.get("accounts"):
    db.set("accounts", [])
if not db.get("orders"):
    db.set("orders", 1)

def get_user(uid):
    u = db.get(f"user_{uid}")
    if not isinstance(u, dict):
        u = {"id": uid, "users": [], "coins": 0, "premium": False}
        db.set(f"user_{uid}", u)
    return u

def add_order():
    d = db.get("orders")
    d = (int(d) + 1) if isinstance(d, (int, str)) and str(d).isdigit() else 1
    db.set("orders", d)
    return d

SERVICE_MAP = {
    "تصويت لايكات مسابقات": ("vote", "votes", "تصويت"),
    "رشق تفاعلات اختياري": ("react", "react", "تفاعلات اختياري"),
    "رشق تفاعلات عشوائي": ("react", "reactsrandom", "تفاعلات عشوائي"),
    "رشق توجيهات علي منشور القناة": ("forward", "forward", "توجيهات"),
    "رشق مشاهدات": ("view", "view", "مشاهدات"),
    "رشق استفتاء": ("poll", "poll", "استفتاء"),
    "رشق روابط دعوة بدون اشتراك اجبارى": ("linkbot", "linkbot", "دعوة بدون اشتراك"),
    "رشق اعضاء قناة عامة": ("member", "members", "أعضاء قناة عامة"),
    "رشق اعضاء قناة خاصة": ("member", "membersp", "أعضاء قناة خاصة"),
    "رشق مستخدمين البوت": ("userbot", "userbot", "مستخدمين بوت"),
    "رشق تعليقات": ("comments", "comments", "تعليقات"),
    "رشق روابط دعوة اشتراك اجبارى": ("linkbot2", "linkbot2", "دعوة باشتراك إجباري"),
}

PENDING = {}

def handle_service_button(bot, message):
    text = (message.text or "").strip()
    if text not in SERVICE_MAP:
        return False
    price_key, mode, label = SERVICE_MAP[text]
    price = int(PRICES.get(price_key, 100))
    uid = message.from_user.id
    user = get_user(uid)
    accs = db.get("accounts") or []
    PENDING[uid] = {"step": "amount", "mode": mode, "price_key": price_key, "price": price, "label": label}
    bot.send_message(
        message.chat.id,
        f"• الخدمة: <b>{label}</b>\n• سعر الوحدة: <b>{price}</b> نقطة\n• رصيدك: <b>{user.get('coins', 0)}</b> نقطة\n• الحسابات المتاحة: <b>{len(accs)}</b>\n\n• أرسل الآن <b>الكمية</b> المطلوبة:",
        parse_mode="HTML",
    )
    return True

def handle_pending_input(bot, message):
    uid = message.from_user.id
    st = PENDING.get(uid)
    if not st:
        return False
    text = (message.text or "").strip()
    step = st.get("step")

    if step == "amount":
        try:
            amount = int(text)
            if amount < 1 or amount > 500:
                raise ValueError()
        except Exception:
            bot.send_message(message.chat.id, "• أرسل رقماً صحيحاً بين 1 و 500.")
            return True
        st["amount"] = amount
        if st["mode"] == "react":
            st["step"] = "emoji"
            bot.send_message(message.chat.id, "• أرسل الآن التفاعل المطلوب (مثال: 🔥 أو 👍).")
        elif st["mode"] == "votes":
            st["step"] = "delay"
            bot.send_message(message.chat.id, "• أرسل وقت الانتظار بالثواني (0 للفوري).")
        elif st["mode"] == "comments":
            st["step"] = "url"
            bot.send_message(message.chat.id, "• أرسل رابط المنشور من مجموعة المناقشة.")
        else:
            st["step"] = "url"
            bot.send_message(message.chat.id, "• أرسل الآن الرابط أو المعرف المطلوب.")
        return True

    if step == "emoji":
        st["emoji"] = text
        st["step"] = "url"
        bot.send_message(message.chat.id, "• أرسل الآن رابط المنشور.")
        return True

    if step == "delay":
        try:
            delay = int(text)
            if delay < 0 or delay > 500:
                raise ValueError()
        except Exception:
            bot.send_message(message.chat.id, "• أرسل وقتاً بين 0 و 500.")
            return True
        st["delay"] = delay
        st["step"] = "url"
        bot.send_message(message.chat.id, "• أرسل الآن رابط المنشور.")
        return True

    if step == "url":
        st["url"] = text
        if st["mode"] == "comments":
            st["step"] = "comment_text"
            bot.send_message(message.chat.id, "• أرسل نص التعليق (أقل من 100 حرف).")
            return True
        PENDING.pop(uid, None)
        threading.Thread(target=_run_job, args=(bot, message, st), daemon=True).start()
        return True

    if step == "comment_text":
        st["comment_text"] = text[:100]
        PENDING.pop(uid, None)
        threading.Thread(target=_run_job, args=(bot, message, st), daemon=True).start()
        return True

    return False

def _run_job(bot, message, st):
    import apis
    uid = message.from_user.id
    amount = st["amount"]
    price = st["price"]
    url = st["url"]
    mode = st["mode"]
    user = get_user(uid)
    total_cost = amount * price

    if int(user.get("coins", 0)) < total_cost:
        bot.send_message(message.chat.id, f"• نقاطك غير كافية. المطلوب: {total_cost}، رصيدك: {user.get('coins', 0)}.")
        return

    accs = db.get("accounts") or []
    if not accs:
        bot.send_message(message.chat.id, "• لا توجد حسابات/جلسات مسجلة في قاعدة البيانات حالياً.")
        return

    bot.send_message(message.chat.id, f"• تم بدء تنفيذ <b>{st['label']}</b> — الكمية: {amount}", parse_mode="HTML")
    if SUDO:
        try:
            bot.send_message(SUDO, f"• طلب جديد: {st['label']}\n• المستخدم: {uid}\n• الكمية: {amount}\n• الرابط: {url}")
        except Exception:
            pass

    ok, fail = 0, 0
    for acc in accs:
        if ok >= amount:
            break
        sess = acc.get("s")
        if not sess:
            continue
        try:
            if mode == "votes":
                res = asyncio.run(apis.vote_one(sess, url, st.get("delay", 0)))
            elif mode == "react":
                res = asyncio.run(apis.reactions(sess, url, st.get("emoji", "👍")))
            elif mode == "reactsrandom":
                res = asyncio.run(apis.reaction(sess, url))
            elif mode == "forward":
                res = asyncio.run(apis.forward(sess, url))
            elif mode == "view":
                res = asyncio.run(apis.view(sess, url))
            elif mode == "poll":
                res = asyncio.run(apis.poll(sess, url, 0))
            elif mode == "linkbot":
                parts = url.split("?start=")
                res = asyncio.run(apis.linkbot(sess, "@" + parts[0].split("/")[-1], "/start " + parts[1])) if len(parts) == 2 else False
            elif mode in ("members", "membersp"):
                res = asyncio.run(apis.join_chatp(sess, url) if mode == "membersp" else apis.join_chat(sess, url.replace("https://t.me/", "").replace("@", "")))
            elif mode == "userbot":
                res = asyncio.run(apis.userbot(sess, url.replace("https://t.me/", "").replace("@", "")))
            elif mode == "comments":
                res = asyncio.run(apis.send_comment(sess, url, st.get("comment_text", "")))
            elif mode == "linkbot2":
                parts = url.split("?start=")
                res = asyncio.run(apis.linkbot2(sess, "@" + parts[0].split("/")[-1], "/start " + parts[1], url.split("/")[-2])) if len(parts) == 2 else False
            else:
                res = False
            if res == "o":
                continue
            if res:
                ok += 1
            else:
                fail += 1
        except Exception:
            fail += 1

    if ok > 0:
        user["coins"] = max(0, int(user.get("coins", 0)) - ok * price)
        db.set(f"user_{uid}", user)
        add_order()

    bot.send_message(message.chat.id, f"• انتهى التنفيذ ✅\n• نجح: {ok} | فشل: {fail}\n• المخصوم: {ok * price} نقطة")

# === DIRECT_API_DEV_PATCH ===
import telebot as _tb
_DEV_FOOTER = '\n\n🛠 المطور: @Mido_Boss1'
_DEV_TAG = "@Mido_Boss1"

def _should_tag(text: str) -> bool:
    if not isinstance(text, str) or not text.strip():
        return False
    if _DEV_TAG in text:
        return False
    keys = ("الخدمة:", "الكمية", "رقماً صحيحاً", "طلبك", "القسم:", "الدعم", "تم استلام", "اختر من الأزرار")
    return any(k in text for k in keys)

if hasattr(_tb, "apihelper") and hasattr(_tb.apihelper, "_make_request"):
    _orig_req = _tb.apihelper._make_request
    def _patched_req(token, method_name, method="get", params=None, files=None, **kwargs):
        if method_name in ("sendMessage", "editMessageText") and isinstance(params, dict):
            txt = params.get("text")
            if _should_tag(txt):
                params = dict(params)
                params["text"] = (txt.rstrip() + _DEV_FOOTER)[:4090]
                params.pop("parse_mode", None)
        return _orig_req(token, method_name, method=method, params=params, files=files, **kwargs)
    _tb.apihelper._make_request = _patched_req
    print("PATCHED_APIHELPER_OK", __name__)

# === CLEAN_HTML_DEV_PATCH ===
import re as _re, telebot as _tb
_DEV = "@Mido_Boss1"
_FOOTER = '\n\n🛠 المطور: @Mido_Boss1'

def _clean_bot_text(text: str) -> str:
    if not isinstance(text, str) or not text.strip():
        return text
    t = _re.sub(r"</?b[^>]*>", "", text, flags=_re.I)
    t = _re.sub(r"</?code[^>]*>", "", t, flags=_re.I)
    t = _re.sub(r"</?i[^>]*>", "", t, flags=_re.I)
    t = t.replace("@username", _DEV).replace("&lt;", "<").replace("&gt;", ">")
    # إزالة أي تذييل قديم مكرر قبل إضافة النسخة النظيفة
    t = _re.sub(r"(\n\s*🛠\s*المطور:\s*@?\S+)+\s*$", "", t)
    keys = ("الخدمة:", "الكمية", "رقماً صحيحاً", "طلبك", "القسم:", "الدعم", "تم استلام", "اختر من الأزرار", "شرح ", "للتواصل")
    if any(k in t for k in keys) or len(t) > 35:
        t = t.rstrip() + _FOOTER
    return t[:4090]

if hasattr(_tb, "apihelper") and hasattr(_tb.apihelper, "_make_request"):
    _orig = _tb.apihelper._make_request
    def _clean_req(token, method_name, method="get", params=None, files=None, **kwargs):
        if method_name in ("sendMessage", "editMessageText") and isinstance(params, dict) and "text" in params:
            params = dict(params)
            params["text"] = _clean_bot_text(params["text"])
            params.pop("parse_mode", None)
        return _orig(token, method_name, method=method, params=params, files=files, **kwargs)
    _tb.apihelper._make_request = _clean_req
