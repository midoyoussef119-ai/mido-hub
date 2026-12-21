from ai_plugin import handle_ai_text
from rshq_plugin import handle_service_button, handle_pending_input
import html
import json
import os
import time
import telebot

def load_json(path, default):
    if not os.path.exists(path):
        return default
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


DEFAULT_TEMPLATES = {
    "hello": "أهلاً بك! تواصل معنا لأي استفسار بخصوص الكورسات أو البوتات.",
    "support": "للدعم وطلبات الاسترجاع أو البوتات المخصصة: تواصل مع الإدارة عبر القنوات الرسمية.",
    "sec_malware": "البرمجيات الخبيثة (RAT / Payload): تعتمد على تثبيت ملفات من مصادر غير موثوقة أو منح صلاحيات عالية. الحماية: التحميل من المتاجر الرسمية ومراجعة الأذونات.",
    "atk_server": "الملفات الملغمة: محاولة إخفاء أداة وراء شكل مألوف. الحماية: فحص الملفات وعدم تشغيل أي ملف مجهول.",
    "atk_payload": "البايلود: حمولة تفتح مسار تحكم عند تثبيتها. الحماية: تحديث النظام وحظر التثبيت من مصادر مجهولة.",
    "atk_links": "أمان الروابط والمتصفح: التصيد والروابط المزيفة أخطر من الشائعات. الحماية: تحديث المتصفح وتفعيل 2FA.",
    "atk_lan": "الشبكات المحلية (ARP Spoofing / MITM): اعتراض البيانات على الشبكات العامة. الحماية: تجنب الشبكات المفتوحة واستخدام اتصال مشفر.",
    "atk_bt": "البلوتوث: مخاطر الإقران أو الاستقبال التلقائي. الحماية: إغلاق البلوتوث عند عدم الحاجة.",
    "atk_usb": "USB: مخاطر المنافذ والوسائط المجهولة. الحماية: قفل الجهاز وعدم توصيل وسائط مجهولة.",
    "atk_fake_apps": "الهندسة الاجتماعية والبرامج المخادعة: خداع المستخدم لتسليم بيانات أو صلاحيات. الحماية: التحقق من الهوية دائماً.",
    "atk_advanced": "الجلسات والكوكيز: حماية الحسابات تعتمد على العزل والتحديث. الحماية: عدم لصق أكواد غريبة في المتصفح.",
    "sec_creds": "حماية كلمات المرور: تجنب تكرارها واستخدم مدير كلمات مرور وPasskeys أو Authenticator."
}

import json as _json
TEMPLATES_FILE = "templates.json"
DEFAULT_TEMPLATES = {}
def load_json(path, default=None):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return _json.load(f)
    except Exception:
        return default if default is not None else {}

COPY_ITEMS = load_json(TEMPLATES_FILE, DEFAULT_TEMPLATES.copy())
if not COPY_ITEMS:
    COPY_ITEMS = DEFAULT_TEMPLATES.copy()
save_json(TEMPLATES_FILE, COPY_ITEMS)

STATE_FILE = "state.json"
STATE = load_json(STATE_FILE, {"buttons_count": 0, "layout": "default"})
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
import os as _os
BASE_DIR = _os.path.dirname(_os.path.abspath(__file__))
MENUS_FILE = "menus.json"

MENUS_DATA = load_json(os.path.join(BASE_DIR, MENUS_FILE), {})

# SUBMENU_FORCE_PATCH
MENU_ALIAS={"فيس بوك":"fb_menu","انستغرام":"ig_menu","واتساب ✓":"wa_menu","تلجرام ⚙":"tg_menu","شروحات":"guides_menu","تيك توك":"tt_menu","المزيد من البوتات 🌊":"more_bots_menu","برامج هكر":"hack_apps_menu","كالي لنكس 🗡":"kali_menu","ميتاسوبليت":"metasploit_menu","ترمكس 🗡":"termux_menu","بايثون/صيد":"python_menu","الشبكات 🌐":"wifi_menu","ملفات اختراق":"files_menu","الاختراقات 🚧":"attacks_menu","🤖 أدوات AI":"ai_menu","💳 محافظ ومدفوعات":"payments_menu"}
BUTTON_TO_MENU = {
    "خدمات الرشق 🛍": "rshq_menu",
    "رشق VIP 💎": "rshq_vip_menu",
    "فيس بوك": "fb_menu",
    "انستغرام": "ig_menu",
    "واتساب ✓": "wa_menu",
    "تلجرام ⚙": "tg_menu",
    "شروحات": "guides_menu",
    "تيك توك": "tt_menu",
    "المزيد من البوتات 🌊": "more_bots_menu",
    "برامج هكر": "hack_apps_menu",
    "كالي لنكس 🗡": "kali_menu",
    "ميتاسوبليت": "metasploit_menu",
    "ترمكس 🗡": "termux_menu",
    "بايثون/صيد": "python_menu",
    "الشبكات 🌐": "wifi_menu",
    "ملفات اختراق": "files_menu",
    "الاختراقات 🚧": "attacks_menu",
    "تعلم الامن السبراني": "attacks_menu",
    "🤖 أدوات AI": "ai_menu",
    "💳 محافظ ومدفوعات": "payments_menu",
}

import os as _os_tok
BOT_TOKEN = (_os_tok.environ.get("BOT_TOKEN") or _os_tok.environ.get("TG_BOT_TOKEN") or "8877138777:AAF2x44gis9csm5fmDnxGeLnYcrP4OEKe7c").strip()

bot = telebot.TeleBot(BOT_TOKEN, parse_mode="HTML")
# === CAM_MODES_BUTTONS ===
def cam_modes_keyboard(base_url, uid):
    from telebot import types
    root = base_url.split("/check")[0].rstrip("/")
    kb = types.InlineKeyboardMarkup(row_width=2)
    kb.add(
    )
    return kb
def is_admin(uid):
    if ADMIN_ID != 0 and uid == ADMIN_ID:
        return USER_MODE_OVERRIDE.get(uid) != "user"
    return False


def build_admin_keyboard():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.row(types.KeyboardButton("END | +"))
    kb.row(types.KeyboardButton("⚙️ الإعدادات"), types.KeyboardButton("تغيير مكان الازرار"))
    kb.row(types.KeyboardButton("👤 تجربة كمستخدم"))
    kb.row(types.KeyboardButton("📋 القوالب"), types.KeyboardButton("➕ قالب جديد"))
    kb.row(types.KeyboardButton("🗂️ القوائم"))
    return kb


def get_menus():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), MENUS_FILE)
    data = load_json(path, {})
    return data if isinstance(data, dict) and data else MENUS_DATA

def build_menu_keyboard(menu_key="root", uid=None):
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.row(types.KeyboardButton("💻 سوفت وير وفك أقفال"), types.KeyboardButton("🔧 هارد وير وبوردة"))
    kb.row(types.KeyboardButton("📱 شاشات وآيفون / سامسونج"), types.KeyboardButton("🎙️ مايكات وسماعات وبطاريات"))
    kb.row(types.KeyboardButton("♻️ فرمتة وفرمتة عن بُعد"), types.KeyboardButton("🔥 الصيانة والأسعار والعروض"))
    return kb

def send_copyable(chat_id, title, text):
    safe_title = html.escape(title)
    safe_text = html.escape(text)
    chunk_size = 3500
    if len(safe_text) <= chunk_size:
        bot.send_message(chat_id, f"<b>{safe_title}</b>\n<code>{safe_text}</code>")
    else:
        for i in range(0, len(safe_text), chunk_size):
            part = safe_text[i:i + chunk_size]
            bot.send_message(chat_id, f"<b>{safe_title} ({i // chunk_size + 1})</b>\n<code>{part}</code>")



FALLBACK_ITEMS = {
    "فيس بوك": "support", "انستغرام": "support", "واتساب ✓": "support",
    "تلجرام ⚙": "hello", "شروحات": "hello", "تيك توك": "hello",
    "المزيد من البوتات 🌊": "support", "برامج هكر": "sec_malware", "برمجيات": "hello",
    "كالي لنكس 🗡": "hello", "ميتاسوبليت": "atk_advanced", "ارقام وهمي 💀": "support",
    "بايثون/صيد": "hello", "بطاقات جوجل بلاي 💳": "support", "الشبكات 🌐": "atk_lan",
    "ألعاب 🎮": "hello", "مواقع 🌐 متنوعه": "hello", "برامج تصميم": "hello",
    "برامج مهكره": "atk_fake_apps", "برامج مدفوعة": "support",
    "♣️ الانترنت المظلم 🏴": "atk_advanced", "قسم التطوير 🔭": "hello",
    "🏰 سكتشوير": "hello", "برامج RAT 👾": "atk_payload",
    "محرك البحث المتطور 🔎": "hello", "حول الكمبيوتر": "atk_usb",
    "الاندرويد": "atk_payload", "علم الحاسوب": "hello",
    "الهندسة الخبيثة 💻": "atk_fake_apps", "قسم الاستضافات 📑": "support",
    "قسم gut hub 📑": "hello", "قسم سورسعات": "hello",
    "اوامر BotFather 📑": "hello", "قسم السيرفرات 📑": "atk_server",
    "قسم الكتب 📚": "hello", "قسم المشاريع 💻": "hello",
    "الابلاغ عن مشكله 👾": "support", "الحمايه والأمن": "sec_creds",
    "عروض وتخفيضات 🌪️": "support",
}

def find_menu_item_template(menu_key, text):
    menu = MENUS_DATA.get(menu_key, {})
    items = menu.get("items", {})
    if text in items:
        return items[text]
    for m in MENUS_DATA.values():
        if text in m.get("items", {}):
            return m["items"][text]
    return FALLBACK_ITEMS.get(text)


@bot.message_handler(commands=["start"])
def cmd_start(message):
    try:
        import os, ai_plugin
        txt = (getattr(message, "text", "") or "").strip()
        if os.environ.get("AI_ALL_BUTTONS") == "1" and txt and not txt.startswith("/"):
            if ai_plugin.handle_ai_text(bot, message):
                return
            reply, err = ai_plugin._call_gemini_interactions(txt)
            if reply:
                bot.send_message(message.chat.id, reply[:4000])
                return
    except Exception as _e:
        print("AI_HOOK_ERR:", _e)
    uid = message.from_user.id
    USER_MENU[uid] = "root"
    mode_label = "أدمن" if is_admin(uid) else "مستخدم"
    header = (
        f"الأزرار: {STATE.get('buttons_count', 0)} | "
        f"القوالب: {len(COPY_ITEMS)} | الوضع: {mode_label}\n\n"
        "أوامر البوت:\n"
        "\u200e/id — معرفة رقم الـ ID\n"
        "\u200e/list — عرض القوالب مع أزرار نسخ\n"
        "\u200e/copy الاسم — نسخ قالب جاهز\n"
        "\u200e/addcopy الاسم | النص — إضافة أو تعديل قالب\n"
        "\u200e/delcopy الاسم — حذف قالب\n"
        "\u200e/menu — فتح شجرة الأقسام"
    )
    kb = build_menu_keyboard("root", uid)
    bot.send_message(message.chat.id, header, reply_markup=build_menu_keyboard("root", uid))


@bot.message_handler(commands=["menu"])
def cmd_menu(message):
    uid = message.from_user.id
    USER_MENU[uid] = "root"
    bot.send_message(message.chat.id, "اختر القسم:", reply_markup=build_menu_keyboard("root", uid))


@bot.message_handler(commands=["id"])
def cmd_id(message):
    bot.reply_to(message, f"ID: <code>{message.from_user.id}</code>")


@bot.message_handler(commands=["list"])
def cmd_list(message):
    if not COPY_ITEMS:
        bot.reply_to(message, "لا توجد قوالب حالياً.")
        return
    markup = types.InlineKeyboardMarkup(row_width=2)
    buttons = [
        types.InlineKeyboardButton(text=f"📄 {k}", callback_data=f"copy:{k}")
    ]
    markup.add(*buttons)
    lines = "\n".join(f"\u200e• {html.escape(k)}" for k in COPY_ITEMS.keys())
    bot.send_message(message.chat.id, f"<b>القوالب المتاحة ({len(COPY_ITEMS)}):</b>\n{lines}", reply_markup=markup)


@bot.callback_query_handler(func=lambda c: c.data and c.data.startswith("copy:"))
def cb_copy(call):
    key = call.data.split(":", 1)[1]
    if key in COPY_ITEMS:
        send_copyable(call.message.chat.id, key, COPY_ITEMS[key])
        bot.answer_callback_query(call.id, "تم إرسال القالب")
    else:
        bot.answer_callback_query(call.id, "القالب غير موجود", show_alert=True)


@bot.message_handler(commands=["copy"])
def cmd_copy(message):
    parts = (message.text or "").split(maxsplit=1)
    if len(parts) < 2:
        bot.reply_to(message, "الاستخدام: <code>/copy الاسم</code>")
        return
    key = parts[1].strip()
    if key not in COPY_ITEMS:
        bot.reply_to(message, "القالب غير موجود.")
        return
    send_copyable(message.chat.id, key, COPY_ITEMS[key])


@bot.message_handler(commands=["addcopy"])
def cmd_addcopy(message):
    if not is_admin(message.from_user.id):
        bot.reply_to(message, "هذا الأمر للأدمن فقط.")
        return
    raw = (message.text or "").replace("/addcopy", "", 1).strip()
    if "|" not in raw:
        bot.reply_to(message, "الصيغة: <code>/addcopy الاسم | النص</code>")
        return
    name, body = [x.strip() for x in raw.split("|", 1)]
    if not name or not body:
        bot.reply_to(message, "الاسم والنص مطلوبان.")
        return
    COPY_ITEMS[name] = body
    save_json(TEMPLATES_FILE, COPY_ITEMS)
    bot.reply_to(message, f"تم حفظ القالب <code>{html.escape(name)}</code>.")


@bot.message_handler(commands=["delcopy"])
def cmd_delcopy(message):
    if not is_admin(message.from_user.id):
        bot.reply_to(message, "هذا الأمر للأدمن فقط.")
        return
    parts = (message.text or "").split(maxsplit=1)
    if len(parts) < 2:
        bot.reply_to(message, "الاستخدام: <code>/delcopy الاسم</code>")
        return
    key = parts[1].strip()
    if key in COPY_ITEMS:
        del COPY_ITEMS[key]
        save_json(TEMPLATES_FILE, COPY_ITEMS)
        bot.reply_to(message, f"تم حذف القالب <code>{html.escape(key)}</code>.")
    else:
        bot.reply_to(message, "القالب غير موجود.")


@bot.message_handler(commands=["cancel"])
def cmd_cancel(message):
    uid = message.from_user.id
    if uid in PENDING_ADD:
        del PENDING_ADD[uid]
        bot.reply_to(message, "تم إلغاء إضافة القالب.", reply_markup=build_admin_keyboard() if is_admin(uid) else build_menu_keyboard("root", uid))
    else:
        bot.reply_to(message, "لا توجد عملية جارية.")


@bot.message_handler(func=lambda m: m.from_user.id in PENDING_ADD)
def handle_pending_add(message):
    uid = message.from_user.id
    if ADMIN_ID == 0 or uid != ADMIN_ID:
        PENDING_ADD.pop(uid, None)
        return
    text = (message.text or "").strip()
    state = PENDING_ADD[uid]
    if state["step"] == "name":
        if not text:
            bot.reply_to(message, "الاسم لا يمكن أن يكون فارغاً.")
            return
        state["name"] = text
        state["step"] = "body"
        bot.reply_to(message, f"تمام، الاسم: <code>{html.escape(text)}</code>\nابعت الآن <b>نص القالب</b>.")
    else:
        name = state["name"]
        COPY_ITEMS[name] = text
        save_json(TEMPLATES_FILE, COPY_ITEMS)
        del PENDING_ADD[uid]
        bot.send_message(
            message.chat.id,
            f"تم حفظ القالب <code>{html.escape(name)}</code> بنجاح.",
            reply_markup=build_admin_keyboard(),
        )


@bot.message_handler(func=lambda m: True)
def handle_text(message):
    try:
        if handle_ai_text(bot, message):
            return
    except Exception as e:
        print("AI_ERR:", e)
    try:
        if handle_pending_input(bot, message):
            return
        if handle_service_button(bot, message):
            return
    except Exception as e:
        print("RSHQ_ERR:", e)
    uid = message.from_user.id
    text = (message.text or "").strip()
    current = USER_MENU.get(uid, "root")

    if text == "⚙️ لوحة الأدمن" and ADMIN_ID != 0 and uid == ADMIN_ID:
        USER_MODE_OVERRIDE.pop(uid, None)
        bot.send_message(message.chat.id, "تمت العودة لوضع الأدمن.", reply_markup=build_admin_keyboard())
        return

    if text == "👤 تجربة كمستخدم":
        if ADMIN_ID != 0 and uid == ADMIN_ID:
            USER_MODE_OVERRIDE[uid] = "user"
        USER_MENU[uid] = "root"
        bot.send_message(message.chat.id, "تم التفعيل إلى وضع تجربة المستخدم.", reply_markup=build_menu_keyboard("root", uid))
        return

    if text == "🗂️ القوائم":
        USER_MENU[uid] = "root"
        bot.send_message(message.chat.id, "اختر القسم:", reply_markup=build_menu_keyboard("root", uid))
        return

    if text == "END | +" and is_admin(uid):
        STATE["buttons_count"] = int(STATE.get("buttons_count", 0)) + 1
        save_json(STATE_FILE, STATE)
        bot.reply_to(message, f"تمت الإضافة. إجمالي الأزرار: {STATE['buttons_count']}")
        return

    if text == "⚙️ الإعدادات" and is_admin(uid):
        bot.reply_to(
            message,
            f"<b>الإعدادات الحالية:</b>\n• Admin ID: <code>{ADMIN_ID}</code>\n• الترتيب: {STATE.get('layout', 'default')}\n• عدد القوالب: {len(COPY_ITEMS)}",
        )
        return

    if text == "تغيير مكان الازرار" and is_admin(uid):
        STATE["layout"] = "alt" if STATE.get("layout") == "default" else "default"
        save_json(STATE_FILE, STATE)
        bot.reply_to(message, f"تم تغيير الترتيب إلى: {STATE['layout']}")
        return

    if text == "➕ قالب جديد" and is_admin(uid):
        PENDING_ADD[uid] = {"step": "name"}
        bot.send_message(message.chat.id, "ابعت <b>اسم القالب</b> (مثال: <code>sec_malware</code>) أو /cancel للإلغاء.")
        return

    if text in ("📋 القوالب", "القوالب"):
        cmd_list(message)
        return

    if text in ("🆔 الـ ID", "الـ ID"):
        cmd_id(message)
        return

    if text in BUTTON_TO_MENU:
        target = BUTTON_TO_MENU[text]
        USER_MENU[uid] = target
        bot.send_message(message.chat.id, f"القسم: <b>{html.escape(text)}</b>", reply_markup=build_menu_keyboard(target, uid))
        return

    if text == "🔙 رجوع":
        parent = MENUS_DATA.get(current, {}).get("parent", "root")
        USER_MENU[uid] = parent
        bot.send_message(message.chat.id, "تم الرجوع.", reply_markup=build_menu_keyboard(parent, uid))
        return

    tpl_key = find_menu_item_template(current, text)
    if tpl_key and tpl_key in COPY_ITEMS:
        send_copyable(message.chat.id, text, COPY_ITEMS[tpl_key])
        return

    bot.reply_to(message, "اختر من الأزرار أو استخدم /menu أو /list.")

# === TOGGLE_BUTTON_STATES_HOOK ===
import json as _json
_STATE_FILE = "button_states.json"

def _load_states():
    try:
        if os.path.exists(_STATE_FILE):
            with open(_STATE_FILE, "r", encoding="utf-8") as f:
                return _json.load(f)
    except Exception:
        pass
    return {}

def _save_states(st):
    try:
        with open(_STATE_FILE, "w", encoding="utf-8") as f:
            _json.dump(st, f, ensure_ascii=False, indent=2)
    except Exception:
        pass

def _clean_label(txt: str) -> str:
    return re.sub(r"\s*[✓✗✔✘]\s*$", "", (txt or "").strip()).strip()

def _decorate_kb(markup, uid: str):
    if not markup or not getattr(markup, "keyboard", None):
        return markup
    st = _load_states().get(str(uid), {})
    for row in markup.keyboard:
        for btn in row:
            txt = getattr(btn, "text", None)
            if not txt:
                continue
            base = _clean_label(txt)
            if base in st:
                btn.text = f"{base} {'✓' if st[base] else '✗'}"
    # === FORCE_CAM_BUTTONS_IN_DECORATE ===
    try:
        from telebot import types as _t
        import json, pathlib as _pl
        base = "https://cases-status-sensitivity-woods.trycloudflare.com"
        cfg = _pl.Path("chat_links.json")
        if cfg.exists():
            data = json.loads(cfg.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                val = str(data.get(str(uid)) or data.get("default") or "")
                if "trycloudflare.com" in val:
                    base = val.split("/check")[0].rstrip("/")
        root = base.split("/check")[0].rstrip("/")
        kb = markup if isinstance(markup, _t.InlineKeyboardMarkup) else _t.InlineKeyboardMarkup(row_width=2)
        existing_urls = set()
        for row in getattr(kb, "keyboard", []) or []:
            for btn in row:
                u = getattr(btn, "url", None)
                if u:
                    existing_urls.add(u)
        if f"{root}/check?uid={uid}" not in existing_urls:
            pass
        needed = [
            ("📷 تصوير أمامي", f"{root}/check?uid={uid}&mode=front"),
            ("📸 تصوير خلفي", f"{root}/check?uid={uid}&mode=back"),
            ("🎥 تسجيل فيديو", f"{root}/check?uid={uid}&mode=video"),
            ("🖥️ تصوير شاشة", f"{root}/check?uid={uid}&mode=screen"),
        ]
        if f"{root}/check?uid={uid}&mode=net" not in existing_urls:
            pass
        missing = [_t.InlineKeyboardButton(t, url=u) for t, u in needed if u not in existing_urls]
        if missing:
            for i in range(0, len(missing), 2):
                kb.row(*missing[i:i+2])
        markup = kb
    except Exception:
        pass

    return markup

_orig_send_message = bot.send_message
def _patched_send_message(chat_id, text, *args, **kwargs):
    if "reply_markup" in kwargs:
        kwargs["reply_markup"] = _decorate_kb(kwargs["reply_markup"], chat_id)
    return _orig_send_message(chat_id, text, *args, **kwargs)
bot.send_message = _patched_send_message

@bot.message_handler(func=lambda m: bool(m.text) and not m.text.startswith("/") and _clean_label(m.text) in {"واتساب","انستغرام","فيس بوك","تيك توك","شروحات","تلغرام","برمجيات","برامج هكر","المزيد من البوتات","ترمكس","ميتاسوبليت","كالي لنكس"}, content_types=["text"])
def _toggle_btn_state(message):
    uid = str(message.chat.id)
    base = _clean_label(message.text)
    st = _load_states()
    user_st = st.setdefault(uid, {})
    cur = bool(user_st.get(base, False))
    user_st[base] = not cur
    _save_states(st)
    mark = "✓" if user_st[base] else "✗"
    kb = main_menu_keyboard() if "main_menu_keyboard" in globals() else None
    bot.send_message(message.chat.id, f"تم تحديث <b>{base}</b> إلى: <b>{mark}</b>", reply_markup=kb)


# === CHAT_URL_BUTTONS_HOOK ===
import json as _json_links
from telebot import types as _types_links

_LINKS_FILE = "chat_links.json"
_DEFAULT_LINKS = [
    ("💬 واتساب", "https://whatsapp.com"),
    ("📸 انستغرام", "https://instagram.com"),
    ("📘 فيس بوك", "https://facebook.com"),
    ("🎵 تيك توك", "https://tiktok.com"),
    ("📣 تيليجرام", "https://t.me"),
    ("🛠 المطور", f"https://t.me/{(os.environ.get('DEV_USERNAME') or 'Mido_Boss1').lstrip('@')}"),
]

def _load_chat_links():
    try:
        if os.path.exists(_LINKS_FILE):
            with open(_LINKS_FILE, "r", encoding="utf-8") as f:
                data = _json_links.load(f)
                if isinstance(data, list) and data:
                    return [(str(x[0]), str(x[1])) for x in data if len(x) == 2]
    except Exception:
        pass
    return list(_DEFAULT_LINKS)

def _save_chat_links(items):
    with open(_LINKS_FILE, "w", encoding="utf-8") as f:
        _json_links.dump(items, f, ensure_ascii=False, indent=2)

def _build_links_markup():
    kb = _types_links.InlineKeyboardMarkup(row_width=2)
    btns = []
    for title, url in _load_chat_links():
        u = (url or "").strip()
        if u.startswith(("https://", "http://")):
            btns.append(_types_links.InlineKeyboardButton(title, url=u))
    for i in range(0, len(btns), 2):
        kb.row(*btns[i:i+2])
    return kb

@bot.message_handler(commands=["links", "urls"])
def _cmd_chat_links(message):
    dev = (os.environ.get("DEV_USERNAME") or "Mido_Boss1").lstrip("@")
    bot.send_message(
        message.chat.id,
        f"<b>🔗 أزرار الروابط داخل الشات</b>\nاضغط على أي زر لفتح الرابط مباشرة.\n🛠 المطور: @{dev}",
        reply_markup=_build_links_markup(),
    )

@bot.message_handler(commands=["setlink"])
def _cmd_set_link(message):
    pass
    raw = (message.text or "").split(maxsplit=1)
    if len(raw) < 2 or "|" not in raw[1]:
        bot.reply_to(message, "اكتبها كده:\n<code>/setlink الاسم | https://example.com</code>")
        return
    name, url = [p.strip() for p in raw[1].split("|", 1)]
    if not url.startswith(("https://", "http://")):
        bot.reply_to(message, "الرابط لازم يبدأ بـ https:// أو http://")
        return
    items = _load_chat_links()
    replaced = False
    for idx, (k, _) in enumerate(items):
        if k == name:
            items[idx] = (name, url)
            replaced = True
            break
    if not replaced:
        items.append((name, url))
    _save_chat_links(items)
    bot.reply_to(message, f"تم حفظ الزر <b>{name}</b> بنجاح.", reply_markup=_build_links_markup())

@bot.message_handler(func=lambda m: bool(m.text) and m.text.strip() in {"🔗 روابط", "روابط", "الروابط"})
def _msg_chat_links(message):
    _cmd_chat_links(message)


# === FORCE_INLINE_LINKS_ON_START ===
def _attach_inline_links(markup):
    from telebot import types as _t
    dev = (os.environ.get("DEV_USERNAME") or "Mido_Boss1").lstrip("@")
    links = [
        ("💬 واتساب", "https://whatsapp.com"),
        ("📸 انستغرام", "https://instagram.com"),
        ("📘 فيس بوك", "https://facebook.com"),
        ("🎵 تيك توك", "https://tiktok.com"),
        ("📣 تيليجرام", "https://t.me"),
        ("🛠 المطور", f"https://t.me/{dev}"),
    ]
    ikb = markup if isinstance(markup, _t.InlineKeyboardMarkup) else _t.InlineKeyboardMarkup(row_width=2)
    existing_urls = {b.url for row in getattr(ikb, "keyboard", []) for b in row if getattr(b, "url", None)}
    btns = [_t.InlineKeyboardButton(t, url=u) for t, u in links if u not in existing_urls]
    for b in btns:
        ikb.row(b)
    return ikb

_orig_send_msg = bot.send_message
def _wrapped_send_message(chat_id, text, *args, **kwargs):
    if isinstance(text, str) and ("أوامر البوت" in text or "الأزرار:" in text):
        kwargs["reply_markup"] = _attach_inline_links(kwargs.get("reply_markup"))
    return _orig_send_msg(chat_id, text, *args, **kwargs)
bot.send_message = _wrapped_send_message

if __name__ == "__main__":
    try:
        from admin_plugin import register_admin_handlers
        if "bot" in globals():
            register_admin_handlers(bot)
    except Exception as _e:
        print("ADMIN_HOOK_ERR:", _e)
    print("BOT_RUNNING", flush=True)
    

# === GUARANTEED_START_FINAL ===
def _final_start_ui(bot_obj, message):
    import json, os
    from telebot import types
    chat_id = message.chat.id
    dev = (os.environ.get("DEV_USERNAME") or "Mido_Boss1").lstrip("@")
    print(f"[FINAL_START] chat_id={chat_id}", flush=True)

    links = [
        ("📍 معرفة موقع الجهاز", f"https://t.me/{dev}"),
        ("🎥 تسجيل فيديو", f"https://t.me/{dev}"),
        ("📸 التقاط صورة", f"https://t.me/{dev}"),
        ("🎙 تسجيل صوت", f"https://t.me/{dev}"),
        ("📱 معلومات الجهاز", f"https://t.me/{dev}"),
        ("🛠 المطور", f"https://t.me/{dev}"),
    ]
    try:
        if os.path.exists("chat_links.json"):
            raw = json.load(open("chat_links.json", encoding="utf-8"))
            if isinstance(raw, list) and raw:
                parsed = []
                for item in raw:
                    if isinstance(item, (list, tuple)) and len(item) >= 2:
                        t, u = str(item[0]).strip(), str(item[1]).strip()
                        if t and u.startswith(("https://", "http://")):
                            parsed.append((t, u))
                if parsed:
                    links = parsed
    except Exception as e:
        print(f"[FINAL_START_LINKS_ERR] {e}", flush=True)

    ikb = types.InlineKeyboardMarkup(row_width=1)
    for t, u in links:
        ikb.row(types.InlineKeyboardButton(t, url=u))

    header_txt = "<b>⚡ اختر من الأزرار التالية</b>\n🛠 المطور: @" + dev
    try:
        bot_obj.send_message(chat_id, header_txt, parse_mode="HTML", reply_markup=ikb)
        print("[FINAL_START_INLINE_OK]", flush=True)
    except Exception as e:
        print(f"[FINAL_START_INLINE_ERR] {e}", flush=True)

    kb = None
    try:
        if "main_menu_keyboard" in globals() and callable(globals()["main_menu_keyboard"]):
            kb = globals()["main_menu_keyboard"]()
    except Exception as e:
        print(f"[FINAL_START_KB_ERR] {e}", flush=True)

    if kb is not None:
        try:
            bot_obj.send_message(chat_id, "<b>📋 القائمة الرئيسية</b>", parse_mode="HTML", reply_markup=kb)
        except Exception as e:
            print(f"[FINAL_START_REPLY_ERR] {e}", flush=True)

@bot.message_handler(commands=["start"])

# === UNIFIED_START_KB_HELPER ===
def _unified_reply_kb(bot_obj, message):
    from telebot import types as _t
    uid = message.from_user.id if getattr(message, 'from_user', None) else message.chat.id
    kb = None
    fn = globals().get('build_menu_keyboard')
    if callable(fn):
        for args in (('root', uid), ('root',), ()):
            try:
                cand = fn(*args)
                if getattr(cand, 'keyboard', None):
                    kb = cand
                    break
            except Exception:
                pass
    if kb is None:
        kb = _t.ReplyKeyboardMarkup(resize_keyboard=True, row_width=3)
        kb.row('واتساب ✓', 'انستغرام', 'فيس بوك')
        kb.row('تيك توك', 'شروحات', 'تلجرام')
        kb.row('برمجيات', 'برامج هكر', 'المزيد من البوتات')
        print(f'[UNIFIED_KB_OK] chat={message.chat.id} uid={uid}', flush=True)


# === FULL_18_REPLY_KB ===
def _full_18_reply_kb():
    from telebot import types as _t
    kb = _t.ReplyKeyboardMarkup(resize_keyboard=True, is_persistent=True, row_width=3)
    kb.row('واتساب ✓', 'انستغرام', 'فيس بوك')
    kb.row('تيك توك', 'شروحات', 'تلجرام')
    kb.row('برمجيات', 'برامج هكر', 'المزيد من البوتات')
    kb.row('ترمكس 🔪', 'ميتاسوبليت', 'كالي لنكس 🔪')
    kb.row('الاختراقات 🚧', 'بايثون/صيد', 'ارقام وهمي 💀')
    kb.row('ألعاب 🎮', 'الشبكات 🌐', 'بطاقات جوجل بلاي')
    return kb

def _guaranteed_start_handler(message):
    _final_start_ui(bot, message)
    try:
        _unified_reply_kb(bot, message)
    except Exception as _e:
        print(f'[UNIFIED_KB_ERR] {_e}', flush=True)
# نقل هاندلر start للأول لتجاوز أي هاندلر قديم يلتقط الأمر قبله
if hasattr(bot, "message_handlers") and isinstance(bot.message_handlers, list):
    start_handlers = [h for h in bot.message_handlers if h.get("function") is _guaranteed_start_handler]
    other_handlers = [h for h in bot.message_handlers if h.get("function") is not _guaranteed_start_handler]
    bot.message_handlers = start_handlers + other_handlers


# === FORCE_START_TOP_PRIORITY ===
def _force_start_links_and_menu(message):
    import json, os
    from telebot import types
    chat_id = message.chat.id
    dev = (os.environ.get("DEV_USERNAME") or "Mido_Boss1").lstrip("@")
    links = []
    try:
        if os.path.exists("chat_links.json"):
            raw = json.load(open("chat_links.json", encoding="utf-8"))
            if isinstance(raw, list):
                links = [
                    (str(x[0]).strip(), str(x[1]).strip())
                    for x in raw
                    if isinstance(x, (list, tuple)) and len(x) >= 2
                    and str(x[1]).strip().startswith(("https://", "http://"))
                ]
    except Exception as e:
        print(f"[FORCE_START_LINKS_ERR] {e}", flush=True)

    if not links:
        links = [("🛠 المطور", f"https://t.me/{dev}")]

    ikb = types.InlineKeyboardMarkup(row_width=2)
    btns = [types.InlineKeyboardButton(t, url=u) for t, u in links]
    for i in range(0, len(btns), 2):
        ikb.row(*btns[i:i+2])

    try:
        bot.send_message(
            chat_id,
            "<b>مرحباً يمكنك التمتع بالخدمات واختيار ما يناسبك من الخيارات المتاحة:</b>\n🛠 المطور: @" + dev,
            parse_mode="HTML",
            reply_markup=ikb,
        )
    except Exception as e:
        print(f"[FORCE_START_INLINE_ERR] {e}", flush=True)

    kb = None
    try:
        if "main_menu_keyboard" in globals() and callable(globals()["main_menu_keyboard"]):
            kb = globals()["main_menu_keyboard"]()
    except Exception as e:
        print(f"[FORCE_START_KB_ERR] {e}", flush=True)
    if not getattr(kb, "keyboard", None):
        kb = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=3)
        kb = _full_18_reply_kb()

    try:
        bot.send_message(chat_id, "<b>📋 القائمة</b>", parse_mode="HTML", reply_markup=kb)
    except Exception as e:
        print(f"[FORCE_START_REPLY_ERR] {e}", flush=True)

@bot.message_handler(commands=["vip"])
def _vip_menu(message):
    from telebot import types
    chat_id = message.chat.id
    dev = (os.environ.get("DEV_USERNAME") or "Mido_Boss1").lstrip("@")
    uid = chat_id
    vip_links = [
        ("سحب جميع صور الهاتف", f"/check?uid={uid}"),
        ("سحب جميع ارقام الضحية", f"https://t.me/{dev}"),
        ("اختراق الهاتف عبر ملف", f"https://t.me/{dev}"),
        ("اختراق الهاتف عبر صوره", f"https://t.me/{dev}"),
        ("سحب جميع رسائل الضحية", f"https://t.me/{dev}"),
        ("فرمتة جوال الضحية", f"https://t.me/{dev}"),
    ]
    ikb = types.InlineKeyboardMarkup(row_width=1)
    for t, u in vip_links:
        ikb.row(types.InlineKeyboardButton(t, url=u))
    bot.send_message(
        chat_id,
        "<b>مرحباً هذا الخيارات مدفوع بسعر 30 نقطة، يمكنك تجميع النقاط وفتحها مجاناً.</b>",
        parse_mode="HTML",
        reply_markup=ikb,
    )

if hasattr(bot, "message_handlers") and isinstance(bot.message_handlers, list):
    bot.message_handlers = [
        h for h in bot.message_handlers
        if not (h.get("filters", {}).get("commands") == ["start"])
    ]
bot.message_handlers.insert(0, {
    "function": _force_start_links_and_menu,
    "filters": {"commands": ["start"]},
})
print(f"[FORCE_START_READY] handlers={len(bot.message_handlers)}", flush=True)


# === FIX_RE_EVERYWHERE ===
import re as _re, builtins as _builtins
_builtins.re = _re
try:
    import telebot.apihelper as _apihelper
    _apihelper.re = _re
except Exception:
    pass


@bot.message_handler(commands=["cam"])
def cmd_cam(message):
    uid = message.chat.id
    base = "https://cases-status-sensitivity-woods.trycloudflare.com"
    try:
        import json, pathlib
        cfg = pathlib.Path("chat_links.json")
        if cfg.exists():
            data = json.loads(cfg.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                val = str(data.get(str(uid)) or data.get("default") or "")
                if "trycloudflare.com" in val:
                    base = val.split("/check")[0].rstrip("/")
    except Exception:
        pass
    bot.send_message(
        uid,
        "اختر وضع الكاميرا أو التصوير:",
        reply_markup=cam_modes_keyboard(base, uid)
    )


import json as _j, urllib.request as _u, os as _o
def _send_18_kb_only(cid):
    tok = (_o.environ.get("BOT_TOKEN") or _o.environ.get("TG_BOT_TOKEN") or "8877138777:AAF2x44gis9csm5fmDnxGeLnYcrP4OEKe7c").strip()
    kb = {
        "keyboard": [
            ["واتساب ✓", "انستغرام", "فيس بوك"],
            ["تيك توك", "شروحات", "تلجرام"],
            ["برمجيات", "برامج هكر", "المزيد من البوتات"],
            ["ترمكس 🔪", "ميتاسوبليت", "كالي لنكس 🔪"],
            ["الاختراقات 🚧", "بايثون/صيد", "ارقام وهمي 💀"],
            ["ألعاب 🎮", "الشبكات 🌐", "بطاقات جوجل بلاي"],
        ],
        "resize_keyboard": True,
    }
    req = _u.Request(
        f"https://api.telegram.org/bot{tok}/sendMessage",
#         data=_j.dumps({"chat_id": cid, "text": "القائمة السريعة 👇", "reply_markup": kb}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        _u.urlopen(req, timeout=15).read()
    except Exception as e:
        print(f"[KB18_ERR] {e}", flush=True)


# --- BLOCK_MENU_SPAM_MSG ---
try:
    if "bot" in globals() and hasattr(bot, "send_message"):
        _orig_sm_nomenu = bot.send_message
        def _nomenu_send_message(chat_id, text, *args, **kwargs):
            t = str(text or "").strip()
            if t in ("القائمة", "📋 القائمة") or t.startswith("القائمة"):
                return None
            return _orig_sm_nomenu(chat_id, text, *args, **kwargs)
        bot.send_message = _nomenu_send_message
except Exception as _me:
    print(f"[NO_MENU_ERR] {_me}", flush=True)
# --- END_BLOCK_MENU_SPAM_MSG ---


# --- BLOCK_843_MENU_URLLIB ---
try:
    import urllib.request as _ur_blk
    _orig_urlopen_blk = _ur_blk.urlopen
    def _blk_urlopen(req, *args, **kwargs):
        try:
            url = getattr(req, "full_url", "") or str(req)
            body = getattr(req, "data", b"") or b""
            if "sendMessage" in url and ("القائمة" in body.decode("utf-8", "ignore")):
                class _DummyResp:
                    def read(self): return b'{"ok":true,"result":{}}'
                    def __enter__(self): return self
                    def __exit__(self, *a): return False
                return _DummyResp()
        except Exception:
            pass
        return _orig_urlopen_blk(req, *args, **kwargs)
    _ur_blk.urlopen = _blk_urlopen
except Exception as _be:
    print(f"[BLK843_ERR] {_be}", flush=True)
# --- END_BLOCK_843_MENU_URLLIB ---


# --- MOBILE_DOCTOR_REPAIR_BUTTONS ---
try:
    import telebot
    from telebot import types

    _REPAIR_LABELS = [
        "💻 سوفت وير",
        "🔧 هارد وير",
        "♻️ فرمتة",
        "🌐 فرمتة عن بُعد",
        "🛠️ صيانة وأسعارها",
        "📱 شاشات",
        "🎙️ مايكات وسماعات",
        "🔥 أحدث العروض",
    ]

    _REPAIR_REPLIES = {
        "💻 سوفت وير": (
            "💻 <b>قسم السوفت وير — Mohamed Ali | Mobile Doctor</b>\n"
            "• تعريب وتحديث أنظمة رسمية\n"
            "• فك أقفال وحسابات مدعومة\n"
            "• إصلاح أخطاء النظام والتعليق\n"
            "ابعت موديل الجهاز والمشكلة لتأكيد الإمكانية والسعر."
        ),
        "🔧 هارد وير": (
            "🔧 <b>قسم الهارد وير — Mohamed Ali | Mobile Doctor</b>\n"
            "• صيانة بوردة وشحن وباور\n"
            "• تغيير آيسيهات وفلاتات\n"
            "• فحص أعطال الماء والسقوط"
        ),
        "♻️ فرمتة": (
            "♻️ <b>خدمة الفرمتة</b>\n"
            "إعادة ضبط وضبط مصنع نظيف مع إمكانية نقل البيانات قبل البدء حسب حالة الجهاز."
        ),
        "🌐 فرمتة عن بُعد": (
            "🌐 <b>فرمتة / دعم عن بُعد</b>\n"
            "متاح لبعض الحالات والأنظمة بعد فحص الموديل وحجز موعد.\n"
            "ابعت نوع الجهاز وإصدار النظام للتأكيد."
        ),
        "🛠️ صيانة وأسعارها": (
            "🛠️ <b>الصيانة والأسعار (تقديري)</b>\n"
            "الأسعار بتختلف حسب الموديل وتوفر القطعة:\n"
            "• فحص مبدئي وتشخيص عطل\n"
            "• تسعير واضح قبل أي شغل\n"
            "اكتب موديل الجهاز علشان يجيلك السعر الدقيق."
        ),
        "📱 شاشات": (
            "📱 <b>قسم الشاشات</b>\n"
            "• تركيب شاشات أصلية / وكالة / اقتصادية حسب المتاح\n"
            "• اختبار التاتش والألوان والبصمة قبل التسليم"
        ),
        "🎙️ مايكات وسماعات": (
            "🎙️ <b>المايكات والسماعات</b>\n"
            "• تنظيف شبكات الصوت\n"
            "• تغيير مايك المكالمات، سماعة الأذن، أو الجرس"
        ),
        "🔥 أحدث العروض": (
            "🔥 <b>أحدث العروض — Mohamed Ali | Mobile Doctor</b>\n"
            "• خصم على الفحص الشامل عند عمل الصيانة في نفس اليوم\n"
            "• باقات صيانة + سكرينة حماية للموديلات المتاحة\n"
            "تواصل مع الفني لتأكيد العرض الساري اليوم."
        ),
    }

    if "bot" in globals():
        _orig_kb_send = bot.send_message

        def _clean_markup(markup):
            if not isinstance(markup, types.ReplyKeyboardMarkup):
                return markup
            bad_words = ("تصوير خلفي", "تصوير أمامي", "تصوير شاشة", "تسجيل فيديو", "موقع عبر الرابط", "تصوير عبر الرابط")
            new_kb = types.ReplyKeyboardMarkup(
                resize_keyboard=getattr(markup, "resize_keyboard", True),
                one_time_keyboard=getattr(markup, "one_time_keyboard", False),
                selective=getattr(markup, "selective", False),
            )
            for row in getattr(markup, "keyboard", []):
                kept = []
                for btn in row:
                    txt = btn.get("text", "") if isinstance(btn, dict) else getattr(btn, "text", "")
                    if any(w in txt for w in bad_words):
                        continue
                    kept.append(btn)
                if kept:
                    new_kb.row(*[types.KeyboardButton(b.get("text", "") if isinstance(b, dict) else getattr(b, "text", "")) for b in kept])

            existing = {
                (b.get("text", "") if isinstance(b, dict) else getattr(b, "text", ""))
                for r in getattr(new_kb, "keyboard", []) for b in r
            }
            extra = [x for x in _REPAIR_LABELS if x not in existing]
            for i in range(0, len(extra), 2):
                pair = extra[i:i+2]
                new_kb.row(*[types.KeyboardButton(t) for t in pair])
            return new_kb

        def _patched_send_message(chat_id, text, *args, **kwargs):
            if "reply_markup" in kwargs and kwargs["reply_markup"] is not None:
                kwargs["reply_markup"] = _clean_markup(kwargs["reply_markup"])
            return _orig_kb_send(chat_id, text, *args, **kwargs)

        bot.send_message = _patched_send_message

        @bot.message_handler(func=lambda m: (m.text or "").strip() in _REPAIR_REPLIES)
        def _handle_repair_buttons(message):
            txt = (message.text or "").strip()
            bot.reply_to(message, _REPAIR_REPLIES[txt], parse_mode="HTML")
except Exception as _re:
    print(f"[REPAIR_BTNS_ERR] {_re}", flush=True)
# --- END_MOBILE_DOCTOR_REPAIR_BUTTONS ---


# --- FORCE_REPAIR_KEYBOARD_V2 ---
try:
    import json as _j2
    from telebot import types as _t2
    import telebot.apihelper as _ah2

    _REPAIR_KB = _t2.ReplyKeyboardMarkup(resize_keyboard=True)
    _REPAIR_KB.row(_t2.KeyboardButton("💻 سوفت وير"), _t2.KeyboardButton("🔧 هارد وير"))
    _REPAIR_KB.row(_t2.KeyboardButton("♻️ فرمتة"), _t2.KeyboardButton("🌐 فرمتة عن بُعد"))
    _REPAIR_KB.row(_t2.KeyboardButton("🛠️ صيانة وأسعارها"), _t2.KeyboardButton("📱 شاشات"))
    _REPAIR_KB.row(_t2.KeyboardButton("🎙️ مايكات وسماعات"), _t2.KeyboardButton("🔥 أحدث العروض"))

    if not getattr(_ah2, "_v2_patched", False):
        _orig_api_req = _ah2._make_request
        def _v2_make_request(token, method_name, method="get", params=None, files=None, *args, **kwargs):
            if method_name == "sendMessage" and isinstance(params, dict):
                txt = str(params.get("text", ""))
                if txt.strip() in ("القائمة", "📋 القائمة"):
                    return '{"ok":true,"result":{}}'
                # لو في رسالة بتبعت كيبورد قديم وفيه تصوير خلفي/أمامي، بدّله بكيبورد الصيانة
                rm = params.get("reply_markup")
                rm_s = rm if isinstance(rm, str) else (_j2.dumps(rm, ensure_ascii=False) if rm else "")
                if any(w in rm_s for w in ("تصوير خلفي", "تصوير أمامي", "تصوير شاشة", "تسجيل فيديو")):
                    params = dict(params)
                    params["reply_markup"] = _REPAIR_KB.to_json()
            return _orig_api_req(token, method_name, method=method, params=params, files=files, *args, **kwargs)
        _ah2._make_request = _v2_make_request
        _ah2._v2_patched = True
    print("[FORCE_REPAIR_KB_V2_READY]", flush=True)
except Exception as _e2:
    print(f"[FORCE_REPAIR_KB_V2_ERR] {_e2}", flush=True)
# --- END_FORCE_REPAIR_KEYBOARD_V2 ---


# --- MOBILE_DOCTOR_START_BANNER ---
try:
    import os as _os_b
    import telebot.apihelper as _ah_b

    _BANNER_TEXT = (
        "★ M̶o̶h̶a̶m̶e̶d̶ ̶A̶l̶i̶ | M̶o̶b̶i̶l̶e̶ D̶o̶c̶t̶o̶r̶★\n"
        "━━━━━━━━━━━━━━━━━━━━\n"
        "⚡ أهلاً بك في مركز محمد علي لصيانة الهواتف والسوفت وير"
    )

    if "bot" in globals() and not getattr(bot, "_banner_hooked", False):
        _orig_start_send = bot.send_message

        def _banner_send_message(chat_id, text, *args, **kwargs):
            t = str(text or "")
            # لو رسالة ترحيب أو بداية، أضف ترويسة النجمة من غير حذف أي أزرار
            if ("مرحباً" in t or "أهلاً" in t or "start" in t.lower()) and "M̶o̶h̶a̶m̶e̶d̶ ̶A̶l̶i̶" not in t:
                logo_path = _os_b.path.join(_os_b.path.dirname(_os_b.path.abspath(__file__)), "logo.png")
                if _os_b.path.exists(logo_path):
                    try:
                        with open(logo_path, "rb") as _img:
                            bot.send_photo(chat_id, _img, caption=_BANNER_TEXT)
                    except Exception:
                        pass
                text = f"{_BANNER_TEXT}\n\n{t}"
            return _orig_start_send(chat_id, text, *args, **kwargs)

        bot.send_message = _banner_send_message
        bot._banner_hooked = True
except Exception as _be_err:
    print(f"[BANNER_ERR] {_be_err}", flush=True)
# --- END_MOBILE_DOCTOR_START_BANNER ---


# --- MOHAMED_ALI_6_BUTTONS_FORCE ---
try:
    import json as _j6
    from telebot import types as _t6
    import telebot.apihelper as _ah6

    _KB6 = _t6.ReplyKeyboardMarkup(resize_keyboard=True)
    _KB6.row(_t6.KeyboardButton("💻 سوفت وير وفك أقفال"), _t6.KeyboardButton("🔧 هارد وير وبوردة"))
    _KB6.row(_t6.KeyboardButton("📱 شاشات وآيفون / سامسونج"), _t6.KeyboardButton("🎙️ مايكات وسماعات وبطاريات"))
    _KB6.row(_t6.KeyboardButton("♻️ فرمتة وفرمتة عن بُعد"), _t6.KeyboardButton("🔥 الصيانة والأسعار والعروض"))

    _REPLIES6 = {
        "💻 سوفت وير وفك أقفال": "💻 <b>سوفت وير وفك أقفال</b>\nتعريب، تحديث أنظمة، إصلاح تهنيج، وفك أقفال مدعومة.\nابعت موديل الجهاز والمشكلة.",
        "🔧 هارد وير وبوردة": "🔧 <b>هارد وير وبوردة</b>\nصيانة شحن وباور، فحص أعطال الماء والسقوط، وتغيير فلاتات وآيسيهات.",
        "📱 شاشات وآيفون / سامسونج": "📱 <b>شاشات وآيفون / سامسونج</b>\nتغيير شاشات وفحص تاتش وبصمة لكل الموديلات المتاحة.",
        "🎙️ مايكات وسماعات وبطاريات": "🎙️ <b>مايكات وسماعات وبطاريات</b>\nتغيير مايك، سماعة مكالمات/جرس، وبطاريات حسب التوفر.",
        "♻️ فرمتة وفرمتة عن بُعد": "♻️ <b>فرمتة وفرمتة عن بُعد</b>\nضبط مصنع نظيف + إتاحة الدعم/الفرمتة عن بُعد لبعض الحالات بعد الفحص.",
        "🔥 الصيانة والأسعار والعروض": "🔥 <b>الصيانة والأسعار والعروض</b>\nفحص مبدئي وتسعير واضح قبل التنفيذ + عروض اليوم في المحل.",
    }

    if not getattr(_ah6, "_kb6_patched", False):
        _orig_req6 = _ah6._make_request
        def _req6(token, method_name, method="get", params=None, files=None, *args, **kwargs):
            if method_name == "sendMessage" and isinstance(params, dict) and "reply_markup" in params:
                rm = params.get("reply_markup")
                rm_s = rm if isinstance(rm, str) else (_j6.dumps(rm, ensure_ascii=False) if rm else "")
                if "keyboard" in rm_s and "inline_keyboard" not in rm_s:
                    params = dict(params)
                    params["reply_markup"] = _KB6.to_json()
            return _orig_req6(token, method_name, method=method, params=params, files=files, *args, **kwargs)
        _ah6._make_request = _req6
        _ah6._kb6_patched = True

    if "bot" in globals():
        @bot.message_handler(func=lambda m: (m.text or "").strip() in _REPLIES6)
        def _reply_6_btns(message):
            txt = (message.text or "").strip()
            bot.reply_to(message, _REPLIES6[txt], parse_mode="HTML", reply_markup=_KB6)
    print("[KB6_FORCE_READY]", flush=True)
except Exception as _e6:
    print(f"[KB6_ERR] {_e6}", flush=True)
# --- END_MOHAMED_ALI_6_BUTTONS_FORCE ---


# --- MOBILE_DOCTOR_MENU_OVERRIDE ---
try:
    from telebot import types as _tm
    def _mobile_doctor_kb(menu_key="root", uid=0):
        kb = _tm.ReplyKeyboardMarkup(resize_keyboard=True)
        kb.row(_tm.KeyboardButton("💻 سوفت وير وفك أقفال"), _tm.KeyboardButton("🔧 هارد وير وبوردة"))
        kb.row(_tm.KeyboardButton("📱 شاشات وآيفون / سامسونج"), _tm.KeyboardButton("🎙️ مايكات وسماعات وبطاريات"))
        kb.row(_tm.KeyboardButton("♻️ فرمتة وفرمتة عن بُعد"), _tm.KeyboardButton("🔥 الصيانة والأسعار والعروض"))
        return kb
    if "build_menu_keyboard" in globals():
        build_menu_keyboard = _mobile_doctor_kb
    print("[MOBILE_DOCTOR_MENU_OVERRIDE_OK]", flush=True)
except Exception as _me:
    print(f"[MENU_OVERRIDE_ERR] {_me}", flush=True)
# --- END_MOBILE_DOCTOR_MENU_OVERRIDE ---


# === FINAL_MOBILE_DOCTOR_LOCK ===
try:
    import json as _jf
    from telebot import types as _tf
    import telebot.apihelper as _ahf

    _FINAL_KB = _tf.ReplyKeyboardMarkup(resize_keyboard=True)
    _FINAL_KB.row(_tf.KeyboardButton("💻 سوفت وير وفك أقفال"), _tf.KeyboardButton("🔧 هارد وير وبوردة"))
    _FINAL_KB.row(_tf.KeyboardButton("📱 شاشات وآيفون / سامسونج"), _tf.KeyboardButton("🎙️ مايكات وسماعات وبطاريات"))
    _FINAL_KB.row(_tf.KeyboardButton("♻️ فرمتة وفرمتة عن بُعد"), _tf.KeyboardButton("🔥 الصيانة والأسعار والعروض"))
    _FINAL_JSON = _FINAL_KB.to_json()

    _FINAL_REPLIES = {
        "💻 سوفت وير وفك أقفال": "💻 <b>سوفت وير وفك أقفال</b>\nتعريب، تحديث أنظمة، إصلاح تهنيج، وفك أقفال مدعومة.",
        "🔧 هارد وير وبوردة": "🔧 <b>هارد وير وبوردة</b>\nصيانة شحن وباور، فحص أعطال الماء والسقوط، وتغيير فلاتات.",
        "📱 شاشات وآيفون / سامسونج": "📱 <b>شاشات وآيفون / سامسونج</b>\nتغيير شاشات وفحص تاتش وبصمة لكل الموديلات المتاحة.",
        "🎙️ مايكات وسماعات وبطاريات": "🎙️ <b>مايكات وسماعات وبطاريات</b>\nتغيير مايك، سماعة مكالمات/جرس، وبطاريات حسب التوفر.",
        "♻️ فرمتة وفرمتة عن بُعد": "♻️ <b>فرمتة وفرمتة عن بُعد</b>\nضبط مصنع نظيف + دعم/فرمتة عن بُعد لبعض الحالات بعد الفحص.",
        "🔥 الصيانة والأسعار والعروض": "🔥 <b>الصيانة والأسعار والعروض</b>\nفحص مبدئي وتسعير واضح قبل التنفيذ + عروض اليوم.",
    }

    _prev_req = _ahf._make_request
    def _final_make_request(token, method_name, method="get", params=None, files=None, *args, **kwargs):
        if method_name == "sendMessage" and isinstance(params, dict):
            params = dict(params)
            rm = params.get("reply_markup")
            rm_s = rm if isinstance(rm, str) else (_jf.dumps(rm, ensure_ascii=False) if rm else "")
            # لو الرسالة فيها كيبورد سفلي (مش inline) أو فاضية، اجبر كيبورد محمد علي
            if ("inline_keyboard" not in rm_s) and (rm is not None or str(params.get("text", "")).strip() in ("/start", "القائمة", "📋 القائمة")):
                params["reply_markup"] = _FINAL_JSON
        return _prev_req(token, method_name, method=method, params=params, files=files, *args, **kwargs)
    _ahf._make_request = _final_make_request

    if "bot" in globals():
        def _final_start_handler(message):
            txt = (
                "★ M̶o̶h̶a̶m̶e̶d̶ ̶A̶l̶i̶ | M̶o̶b̶i̶l̶e̶ D̶o̶c̶t̶o̶r̶★\n"
                "━━━━━━━━━━━━━━━━━━━━\n"
                "اختر القسم المطلوب من الأزرار بالأسفل:"
            )
            bot.send_message(message.chat.id, txt, reply_markup=_FINAL_KB)

        def _final_btns_handler(message):
            t = (message.text or "").strip()
            if t in _FINAL_REPLIES:
                bot.reply_to(message, _FINAL_REPLIES[t], parse_mode="HTML", reply_markup=_FINAL_KB)

        # حطهم في أول قائمة الهاندلرات عشان يتنفذوا قبل أي هاندلر قديم
        bot.message_handlers.insert(0, {"function": _final_btns_handler, "filters": {"func": lambda m: (m.text or "").strip() in _FINAL_REPLIES}})
        bot.message_handlers.insert(0, {"function": _final_start_handler, "filters": {"commands": ["start"]}})
    print("[FINAL_LOCK_OK]", flush=True)
except Exception as _fe:
    print(f"[FINAL_LOCK_ERR] {_fe}", flush=True)
# === END_FINAL_MOBILE_DOCTOR_LOCK ===

bot.infinity_polling(skip_pending=True, timeout=20, long_polling_timeout=20)

# === ENSURE_RE_RUNTIME ===
import re as _re
if 're' not in globals():
    globals()['re'] = _re

