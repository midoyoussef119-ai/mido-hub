import re
import json
import os
from telebot import types

DATA_DIR = "admin_data"
os.makedirs(DATA_DIR, exist_ok=True)

USERS_FILE = os.path.join(DATA_DIR, "users.txt")
BANNED_FILE = os.path.join(DATA_DIR, "banned.txt")
CHANNELS_FILE = os.path.join(DATA_DIR, "channels.txt")
STATE_FILE = os.path.join(DATA_DIR, "state.json")

COUNTRY_CODES = {
    "EG": ("Egypt", "+20"),
    "SA": ("Saudi Arabia", "+966"),
    "AE": ("United Arab Emirates", "+971"),
    "LY": ("Libya", "+218"),
    "DZ": ("Algeria", "+213"),
    "MA": ("Morocco", "+212"),
    "TN": ("Tunisia", "+216"),
    "IQ": ("Iraq", "+964"),
    "JO": ("Jordan", "+962"),
    "KW": ("Kuwait", "+965"),
    "QA": ("Qatar", "+974"),
    "BH": ("Bahrain", "+973"),
    "OM": ("Oman", "+968"),
    "LB": ("Lebanon", "+961"),
    "YE": ("Yemen", "+967"),
    "SD": ("Sudan", "+249"),
    "TR": ("Turkey", "+90"),
    "FR": ("France", "+33"),
    "DE": ("Germany", "+49"),
    "GB": ("United Kingdom", "+44"),
    "US": ("United States", "+1"),
}

def get_dev_user() -> str:
    return (os.environ.get("DEV_USERNAME") or "Mido_Boss1").lstrip("@")

def dev_footer() -> str:
    return f"\n\n🛠 المطور: @{get_dev_user()}"

def _read_set(path: str) -> set[str]:
    if not os.path.exists(path):
        return set()
    with open(path, "r", encoding="utf-8") as f:
        return {line.strip() for line in f if line.strip()}

def _append_line(path: str, value: str) -> None:
    s = _read_set(path)
    if value not in s:
        with open(path, "a", encoding="utf-8") as f:
            f.write(value + "\n")

def _remove_line(path: str, value: str) -> None:
    s = _read_set(path)
    s.discard(value)
    with open(path, "w", encoding="utf-8") as f:
        for item in sorted(s):
            f.write(item + "\n")

def _load_state() -> dict:
    if not os.path.exists(STATE_FILE):
        return {"bot_open": True, "force_sub": False, "admin_action": {}}
    with open(STATE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def _save_state(state: dict) -> None:
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)

def is_admin(user_id: int) -> bool:
    raw = os.environ.get("ADMIN_IDS", "")
    admins = {x.strip() for x in raw.split(",") if x.strip()}
    return str(user_id) in admins

def register_user(user_id: int) -> None:
    _append_line(USERS_FILE, str(user_id))

def is_banned(user_id: int) -> bool:
    return str(user_id) in _read_set(BANNED_FILE)

def check_force_sub(bot, user_id: int) -> list[str]:
    state = _load_state()
    if not state.get("force_sub"):
        return []
    missing = []
    for ch in _read_set(CHANNELS_FILE):
        try:
            member = bot.get_chat_member(ch, user_id)
            if member.status not in ("member", "administrator", "creator"):
                missing.append(ch)
        except Exception:
            missing.append(ch)
    return missing

def admin_keyboard() -> types.InlineKeyboardMarkup:
    kb = types.InlineKeyboardMarkup(row_width=2)
    kb.add(
        types.InlineKeyboardButton("المشتركين 👥", callback_data="adm_stats"),
        types.InlineKeyboardButton("إذاعة 📮", callback_data="adm_broadcast"),
        types.InlineKeyboardButton("حظر عضو 🚫", callback_data="adm_ban"),
        types.InlineKeyboardButton("فك حظر ✅", callback_data="adm_unban"),
        types.InlineKeyboardButton("إضافة قناة اشتراك ➕", callback_data="adm_add_ch"),
        types.InlineKeyboardButton("حذف قناة اشتراك ➖", callback_data="adm_del_ch"),
        types.InlineKeyboardButton("تبديل حالة البوت 🔄", callback_data="adm_toggle_bot"),
        types.InlineKeyboardButton("تبديل الاشتراك 🔄", callback_data="adm_toggle_sub"),
    )
    return kb

def register_admin_handlers(bot):
    @bot.message_handler(commands=["admin"])
    def open_admin(message):
        register_user(message.from_user.id)
        if not is_admin(message.from_user.id):
            bot.reply_to(message, "هذا القسم للأدمن فقط." + dev_footer())
            return
        bot.send_message(message.chat.id, "لوحة تحكم البوت:" + dev_footer(), reply_markup=admin_keyboard())

    @bot.message_handler(commands=["code"])
    def country_code(message):
        parts = (message.text or "").split(maxsplit=1)
        if len(parts) < 2:
            bot.reply_to(message, "مثال: /code EG" + dev_footer())
            return
        iso = parts[1].strip().upper()
        info = COUNTRY_CODES.get(iso)
        if not info:
            bot.reply_to(message, "رمز الدولة غير موجود في القائمة." + dev_footer())
            return
        name, dial = info
        bot.reply_to(message, f"{name} ({iso}): {dial}" + dev_footer())

    @bot.callback_query_handler(func=lambda c: c.data and c.data.startswith("adm_"))
    def handle_admin_callbacks(call):
        uid = call.from_user.id
        if not is_admin(uid):
            bot.answer_callback_query(call.id, "غير مسموح", show_alert=True)
            return
        state = _load_state()
        actions = state.setdefault("admin_action", {})

        if call.data == "adm_stats":
            users_count = len(_read_set(USERS_FILE))
            banned_count = len(_read_set(BANNED_FILE))
            bot.answer_callback_query(call.id, f"الأعضاء: {users_count} | المحظورون: {banned_count}", show_alert=True)
        elif call.data == "adm_toggle_bot":
            state["bot_open"] = not state.get("bot_open", True)
            _save_state(state)
            status = "مفتوح ✅" if state["bot_open"] else "مغلق للصيانة 🔒"
            bot.answer_callback_query(call.id, f"حالة البوت: {status}", show_alert=True)
        elif call.data == "adm_toggle_sub":
            state["force_sub"] = not state.get("force_sub", False)
            _save_state(state)
            status = "مفعل ✅" if state["force_sub"] else "معطل ❎"
            bot.answer_callback_query(call.id, f"الاشتراك الإجباري: {status}", show_alert=True)
        else:
            actions[str(uid)] = call.data
            _save_state(state)
            bot.send_message(call.message.chat.id, "أرسل القيمة المطلوبة الآن (أو /cancel للإلغاء)." + dev_footer())
            bot.answer_callback_query(call.id)

    @bot.message_handler(func=lambda m: is_admin(m.from_user.id) and str(m.from_user.id) in _load_state().get("admin_action", {}))
    def handle_admin_input(message):
        uid = str(message.from_user.id)
        state = _load_state()
        act = state["admin_action"].pop(uid, None)
        _save_state(state)
        txt = (message.text or "").strip()
        if txt == "/cancel":
            bot.reply_to(message, "تم الإلغاء." + dev_footer())
            return
        if act == "adm_ban":
            _append_line(BANNED_FILE, txt)
            bot.reply_to(message, f"تم حظر {txt}." + dev_footer())
        elif act == "adm_unban":
            _remove_line(BANNED_FILE, txt)
            bot.reply_to(message, f"تم فك الحظر عن {txt}." + dev_footer())
        elif act == "adm_add_ch":
            _append_line(CHANNELS_FILE, txt)
            bot.reply_to(message, f"تمت إضافة القناة {txt}." + dev_footer())
        elif act == "adm_del_ch":
            _remove_line(CHANNELS_FILE, txt)
            bot.reply_to(message, f"تم حذف القناة {txt}." + dev_footer())
        elif act == "adm_broadcast":
            sent = 0
            for target in _read_set(USERS_FILE):
                try:
                    bot.send_message(int(target), txt + dev_footer())
                    sent += 1
                except Exception:
                    pass
            bot.reply_to(message, f"تم الإرسال إلى {sent} عضو." + dev_footer())
