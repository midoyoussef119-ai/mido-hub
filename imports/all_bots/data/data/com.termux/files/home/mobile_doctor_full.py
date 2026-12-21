import json
import os
import pathlib
import telebot
from telebot import types

TOKEN = os.environ.get("BOT_TOKEN", "8877138777:AAF2x44gis9csm5fmDnxGeLnYcrP4OEKe7c")
ADMIN_IDS = {x.strip() for x in os.environ.get("ADMIN_IDS", "0").split(",") if x.strip() and x.strip() != "0"}

bot = telebot.TeleBot(TOKEN, parse_mode="HTML")

CONTACT_PHONE = "+967 737 658 355"
CONTACT_WA = "https://wa.me/967737658355"
DB_PATH = pathlib.Path(__file__).resolve().parent / "repairs_db.json"

WAITING_QUERY_USERS = set()

def load_db():
    if not DB_PATH.exists():
        return {}
    try:
        data = json.loads(DB_PATH.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}

def save_db(data):
    DB_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

def is_admin(uid):
    if not ADMIN_IDS:
        return True
    return str(uid) in ADMIN_IDS

MAIN_KB = types.ReplyKeyboardMarkup(resize_keyboard=True)
MAIN_KB.row(types.KeyboardButton("🔍 استعلام عن جهاز بالاسم"), types.KeyboardButton("خدمه يمنيه 🇾🇪"))
MAIN_KB.row(types.KeyboardButton("طريقه تعريب الهاتف بدون كمبيوتر"), types.KeyboardButton("موقع 🌐 صيانه الهاتف"))
MAIN_KB.row(types.KeyboardButton("جميع اكواد الايفون"), types.KeyboardButton("جميع اكواد جلاكسي"), types.KeyboardButton("جميع اكواد الاندرويد"))
MAIN_KB.row(types.KeyboardButton("جميع اكواد هواوي"), types.KeyboardButton("جميع اكواد شاومي"), types.KeyboardButton("اكواد اضافيه اندرويد"))
MAIN_KB.row(types.KeyboardButton("تعلم صيانة الهاتف"), types.KeyboardButton("كيف تعرف ان هاتفك مخترق"), types.KeyboardButton("تعريف الهاتف 📵"))
MAIN_KB.row(types.KeyboardButton("💻 سوفت وير وفك أقفال"), types.KeyboardButton("🔧 هارد وير وبوردة"))
MAIN_KB.row(types.KeyboardButton("📱 شاشات وآيفون / سامسونج"), types.KeyboardButton("🔥 الصيانة والأسعار والعروض"))
MAIN_KB.row(types.KeyboardButton("🔋 فحص البطارية والشحن"), types.KeyboardButton("🧾 فاتورة وضمان المحل"))
MAIN_KB.row(types.KeyboardButton("📞 تواصل مع محمد علي"), types.KeyboardButton("رجوع"))

YEMEN_KB = types.ReplyKeyboardMarkup(resize_keyboard=True)
YEMEN_KB.row(types.KeyboardButton("يمن موبايل"), types.KeyboardButton("رموز لمشتركي يمن موبايل"), types.KeyboardButton("خدمه يمن موبايل"))
YEMEN_KB.row(types.KeyboardButton("تفعيل الباقات الخاصه بالنت ❖"), types.KeyboardButton("حماية الحساب من التحويل"))
YEMEN_KB.row(types.KeyboardButton("رجوع"), types.KeyboardButton("رجوع إلى البداية"))

YEMEN_CODES_KB = types.ReplyKeyboardMarkup(resize_keyboard=True)
YEMEN_CODES_KB.row(types.KeyboardButton("1"), types.KeyboardButton("2"), types.KeyboardButton("3"), types.KeyboardButton("4"))
YEMEN_CODES_KB.row(types.KeyboardButton("5"), types.KeyboardButton("6"), types.KeyboardButton("7"), types.KeyboardButton("8"))
YEMEN_CODES_KB.row(types.KeyboardButton("9"), types.KeyboardButton("10"), types.KeyboardButton("11"), types.KeyboardButton("12"))
YEMEN_CODES_KB.row(types.KeyboardButton("تفعيل الباقات الخاصه بالنت ❖"))
YEMEN_CODES_KB.row(types.KeyboardButton("رجوع"), types.KeyboardButton("رجوع إلى البداية"))

ARABIZE_KB = types.ReplyKeyboardMarkup(resize_keyboard=True)
ARABIZE_KB.row(types.KeyboardButton("البرنامج ☠️"), types.KeyboardButton("الشرح 🔥"))
ARABIZE_KB.row(types.KeyboardButton("رجوع"), types.KeyboardButton("رجوع إلى البداية"))

YEMEN_MENU_TEXT = (
    "❖ رموز تهمك لمشتركي يمن موبايل ❖\n"
    "1 — تنبيه بوجود مكالمة *74# للإلغاء *740#\n"
    "2 — تحويل المكالمات (مشغول) *90# للإلغاء *900#\n"
    "3 — تحويل المكالمات (عدم الرد) *92# للإلغاء *920#\n"
    "4 — تحويل المكالمات (مغلق) *68# للإلغاء *680#\n"
    "5 — تحويل المكالمات كلها *72# للإلغاء *720#\n"
    "6 — إلغاء تحويل كل المكالمات *730#\n"
    "7 — خدمة عدم الإزعاج للتفعيل *80# للإلغاء *800#\n"
    "8 — للاتصال بالشركة والاستعلام 7777777 أو 121\n"
    "9 — خدمة سلفني *100# للحصول على 100 ريال\n"
    "10 — اتصل بي *555* ثم ادخل الرقم بعد النجمة\n"
    "11 — للاستعلام عن رصيد باقة مزايا أو النت أرسل رصيد لـ 181\n"
    "12 — الاستعلام عن خدمات الإنترنت: موبايل نت 123 مجاناً"
)

YEMEN_ITEMS = {
    "1": "• تنبيه بوجود مكالمة *74# للإلغاء *740#",
    "2": "• تحويل المكالمات (مشغول) *90# للإلغاء *900#",
    "3": "• تحويل المكالمات (عدم الرد) *92# للإلغاء *920#",
    "4": "• تحويل المكالمات (مغلق) *68# للإلغاء *680#",
    "5": "• تحويل المكالمات كلها *72# للإلغاء *720#",
    "6": "• إلغاء تحويل كل المكالمات *730#",
    "7": "• خدمة عدم الإزعاج للتفعيل *80# للإلغاء *800#",
    "8": "• للاتصال بالشركة والاستعلام 7777777 أو 121",
    "9": "• خدمة سلفني *100# للحصول على 100 ريال",
    "10": "• اتصل بي *555* ثم ادخل الرقم بعد النجمة",
    "11": "• للاستعلام عن رصيد باقة مزايا أو النت أرسل رصيد لرقم 181",
    "12": "• الاستعلام عن خدمات الإنترنت: موبايل نت 123 مجاناً",
}

REPLIES = {
    "يمن موبايل": YEMEN_MENU_TEXT,
    "رموز لمشتركي يمن موبايل": YEMEN_MENU_TEXT,
    "خدمه يمن موبايل": YEMEN_MENU_TEXT,
    "تفعيل الباقات الخاصه بالنت ❖": (
        "❖ تفعيل الباقات الخاصة بالنت ❖\n"
        "• أولاً: باقات نت 3G يمن موبايل — راجع التطبيق الرسمي أو خدمة 123 / 181 للباقات السارية.\n"
        "• تأكد من تفعيل بيانات الهاتف وضبط APN حسب توجيه الشركة."
    ),
    "حماية الحساب من التحويل": (
        "🛡️ <b>حماية الحساب من التحويل</b>\n"
        "• لا تفعّل أكواد تحويل المكالمات (*72# وغيرها) بناءً على طلب أي شخص مجهول.\n"
        "• للتحقق من التحويل استخدم *#21# / *#61# / *#62# / *#67# وللإلغاء في يمن موبايل راجع *730#."
    ),
    "موقع 🌐 صيانه الهاتف": (
        "موقع جديد وجدير من نوعه تكتب اسم أي جهاز يعلمك كيف تصنعه وتصلح الأخطاء من 0 "
        "مثل تغيير شاشة الهاتف والكمبيوتر وكل شيء فقط ادخل اسم الجهاز الذي تريد أن تعرف الحل الظاهر لديه\n"
        "https://www.ifixit.com"
    ),
    "جميع اكواد الايفون": (
        "*#06# — إظهار رقم IMEI\n*#21# — حالة نقل المكالمات\n*#30# — عرض رقم المتصل\n"
        "*#33# — المكالمات المحظورة\n*#43# — انتظار المكالمات\n*#61# — تحويل عند عدم الرد\n"
        "*#62# — تحويل عند الإغلاق أو خارج التغطية\n*#67# — تحويل عند الانشغال"
    ),
    "جميع اكواد جلاكسي": (
        "جميع أكواد جلاكسي:\n• *2767*3855# : فرمتة شاملة\n• *#0228# : معلومات البطارية\n"
        "• *#9900# : SysDump\n• *#0808# : إعدادات USB\n• *#12580*369# : الهاردوير\n• *#0*# : اختبارات الشاشة"
    ),
    "جميع اكواد الاندرويد": "• *#06# — IMEI\n• *#1234# — Firmware\n• *#12580*369# — الهاتف + PDA\n• *#*#4636#*#* — معلومات الهاتف",
    "اكواد اضافيه اندرويد": "• *#*#2664#*#* — اللمس\n• *#*#1472365#*#* — GPS\n• *#0289# — الصوت\n• *#*#232339#*#* — Wi-Fi",
    "جميع اكواد هواوي": "• *#*#2846579#*#* — قائمة المشروع\n• *#*#6130#*#* — معلومات الهاتف\n• *#06# — IMEI",
    "جميع اكواد شاومي": "• *#*#64663#*#* — قائمة CIT\n• *#*#6484#*#* — الحساسات واللمس\n• *#06# — IMEI",
    "كيف تعرف ان هاتفك مخترق": (
        "علامات شائعة تستدعي الفحص:\n1- استهلاك سريع للبطارية\n2- ثقل أو سخونة مستمرة\n"
        "3- إعلانات أو تطبيقات غير معروفة\n4- جلسات أو أرقام غريبة في الحسابات"
    ),
    "تعلم صيانة الهاتف": "🛠️ <b>تعلم صيانة الهاتف</b>\nأساسيات الفحص، قياس البوردة، فك وتركيب الشاشات، والسوفت وير الرسمي.",
    "تعريف الهاتف 📵": "📵 <b>تعريف الهاتف</b>\nتعريفات USB (ADB / Fastboot / MediaTek / Qualcomm / Samsung).",
    "البرنامج ☠️": "📦 <b>البرنامج</b>\nأدوات التعريب والتعريفات حسب موديل الجهاز وإصداره.",
    "الشرح 🔥": "🎬 <b>الشرح</b>\nتفعيل خيارات المطور، مراجعة التوافق، ثم تطبيق الحزمة المناسبة.",
    "💻 سوفت وير وفك أقفال": "💻 <b>سوفت وير وفك أقفال</b>\nتعريب، تحديث أنظمة، إصلاح تهنيج، وفك أقفال مدعومة.",
    "🔧 هارد وير وبوردة": "🔧 <b>هارد وير وبوردة</b>\nصيانة شحن وباور، فحص أعطال الماء والسقوط، وتغيير فلاتات.",
    "📱 شاشات وآيفون / سامسونج": "📱 <b>شاشات وآيفون / سامسونج</b>\nتغيير شاشات وفحص تاتش وبصمة لكل الموديلات المتاحة.",
    "🔥 الصيانة والأسعار والعروض": "🔥 <b>الصيانة والأسعار والعروض</b>\nفحص مبدئي وتسعير واضح قبل التنفيذ + عروض اليوم.",
    "🔋 فحص البطارية والشحن": "🔋 <b>فحص البطارية والشحن</b>\nفحص سحب الأمبير والـ USB Tester والبطارية والشاحن.",
    "🧾 فاتورة وضمان المحل": "🧾 <b>فاتورة وضمان المحل</b>\nتسجيل الموديل، IMEI، العطل، والقطعة المركبة؛ الضمان لا يشمل الكسر أو السوائل.",
    "📞 تواصل مع محمد علي": f"📞 <b>MohammedAli</b>\nالرقم: <code>{CONTACT_PHONE}</code>\nواتساب: {CONTACT_WA}",
}

def lookup_device(query_name):
    q = query_name.strip().lower()
    db = load_db()
    matches = []
    for key, rec in db.items():
        name_s = str(rec.get("name", key)).lower()
        if q in name_s or q == key.lower():
            matches.append(rec)
    return matches

@bot.message_handler(commands=["start"])
def start(m):
    WAITING_QUERY_USERS.discard(m.chat.id)
    txt = (
        "★ M̶o̶h̶a̶m̶e̶d̶ ̶A̶l̶i̶ | M̶o̶b̶i̶l̶e̶ D̶o̶c̶t̶o̶r̶★\n"
        "━━━━━━━━━━━━━━━━━━━━\n"
        f"للتواصل: <code>{CONTACT_PHONE}</code>\n"
        "اختر القسم المطلوب أو استعلم عن جهازك بالاسم:"
    )
    bot.send_message(m.chat.id, txt, reply_markup=MAIN_KB)

@bot.message_handler(commands=["add_device"])
def add_device_cmd(m):
    if not is_admin(m.from_user.id):
        bot.reply_to(m, "هذا الأمر مخصص لإدارة المحل.")
        return
    raw = m.text.replace("/add_device", "", 1).strip()
    parts = [x.strip() for x in raw.split("|")]
    if len(parts) < 3:
        bot.reply_to(m, "الصيغة:\n<code>/add_device الاسم | الجهاز | الحالة | ملاحظة</code>")
        return
    name, device, status = parts[0], parts[1], parts[2]
    note = parts[3] if len(parts) > 3 else ""
    db = load_db()
    db[name.lower()] = {"name": name, "device": device, "status": status, "note": note}
    save_db(db)
    bot.reply_to(m, f"✅ تم تسجيل جهاز <b>{name}</b> ({device}) — الحالة: <b>{status}</b>")

@bot.message_handler(commands=["set_status"])
def set_status_cmd(m):
    if not is_admin(m.from_user.id):
        bot.reply_to(m, "هذا الأمر مخصص لإدارة المحل.")
        return
    raw = m.text.replace("/set_status", "", 1).strip()
    parts = [x.strip() for x in raw.split("|")]
    if len(parts) < 2:
        bot.reply_to(m, "الصيغة:\n<code>/set_status الاسم | الحالة الجديدة</code>")
        return
    name, status = parts[0], parts[1]
    db = load_db()
    key = name.lower()
    if key not in db:
        bot.reply_to(m, "الاسم غير موجود، استخدم /add_device أولاً.")
        return
    db[key]["status"] = status
    save_db(db)
    bot.reply_to(m, f"✅ تم تحديث حالة <b>{db[key]['name']}</b> إلى: <b>{status}</b>")

@bot.message_handler(commands=["devices"])
def list_devices_cmd(m):
    if not is_admin(m.from_user.id):
        bot.reply_to(m, "هذا الأمر مخصص لإدارة المحل.")
        return
    db = load_db()
    if not db:
        bot.reply_to(m, "لا توجد أجهزة مسجلة حالياً.")
        return
    lines = ["📋 <b>الأجهزة المسجلة:</b>"]
    for rec in db.values():
        lines.append(f"• {rec.get('name')} — {rec.get('device')} | <b>{rec.get('status')}</b>")
    bot.reply_to(m, "\n".join(lines))

@bot.message_handler(func=lambda m: (m.text or "").strip() == "🔍 استعلام عن جهاز بالاسم")
def ask_device_name(m):
    WAITING_QUERY_USERS.add(m.chat.id)
    bot.send_message(
        m.chat.id,
        "🔍 اكتب <b>الاسم</b> المسجّل به الجهاز عند المحل للاستعلام عن حالته:",
        reply_markup=MAIN_KB,
    )

@bot.message_handler(func=lambda m: (m.text or "").strip() == "خدمه يمنيه 🇾🇪")
def yemen_menu(m):
    WAITING_QUERY_USERS.discard(m.chat.id)
    bot.send_message(m.chat.id, "خدمة يمنية 🇾🇪 — اختر القسم:", reply_markup=YEMEN_KB)

@bot.message_handler(func=lambda m: (m.text or "").strip() in ("يمن موبايل", "رموز لمشتركي يمن موبايل", "خدمه يمن موبايل"))
def yemen_codes_menu(m):
    bot.send_message(m.chat.id, YEMEN_MENU_TEXT, reply_markup=YEMEN_CODES_KB)

@bot.message_handler(func=lambda m: (m.text or "").strip() in YEMEN_ITEMS)
def yemen_item(m):
    k = (m.text or "").strip()
    bot.reply_to(m, YEMEN_ITEMS[k], reply_markup=YEMEN_CODES_KB)

@bot.message_handler(func=lambda m: (m.text or "").strip() == "طريقه تعريب الهاتف بدون كمبيوتر")
def arabize_menu(m):
    WAITING_QUERY_USERS.discard(m.chat.id)
    bot.send_message(m.chat.id, "طريقة تعريب الهاتف بدون كمبيوتر — اختر القسم:", reply_markup=ARABIZE_KB)

@bot.message_handler(func=lambda m: (m.text or "").strip() in ("رجوع", "رجوع إلى البداية"))
def back_menu(m):
    WAITING_QUERY_USERS.discard(m.chat.id)
    bot.send_message(m.chat.id, "القائمة الرئيسية:", reply_markup=MAIN_KB)

@bot.message_handler(func=lambda m: (m.text or "").strip() in REPLIES)
def handle_replies(m):
    WAITING_QUERY_USERS.discard(m.chat.id)
    t = (m.text or "").strip()
    kb = YEMEN_KB if t == "تفعيل الباقات الخاصه بالنت ❖" else (ARABIZE_KB if t in ("البرنامج ☠️", "الشرح 🔥") else MAIN_KB)
    bot.reply_to(m, REPLIES[t], reply_markup=kb)

@bot.message_handler(func=lambda m: m.chat.id in WAITING_QUERY_USERS and bool((m.text or "").strip()))
def handle_device_query(m):
    q = (m.text or "").strip()
    WAITING_QUERY_USERS.discard(m.chat.id)
    matches = lookup_device(q)
    if not matches:
        bot.reply_to(
            m,
            f"⏳ <b>انتظر الرد عليك</b>\n"
            f"لم يتم العثور على سجل باسم «{q}» حالياً، وسيتم مراجعة طلبك والرد عليك.\n"
            f"للتواصل المباشر: <code>{CONTACT_PHONE}</code>",
            reply_markup=MAIN_KB,
        )
        return
    lines = [f"📱 <b>نتيجة الاستعلام عن «{q}»:</b>"]
    for rec in matches:
        line = f"• الاسم: <b>{rec.get('name')}</b> | الجهاز: {rec.get('device')} | الحالة: <b>{rec.get('status')}</b>"
        if rec.get("note"):
            line += f"\n  ملاحظة: {rec.get('note')}"
        lines.append(line)
    bot.reply_to(m, "\n".join(lines), reply_markup=MAIN_KB)

bot.infinity_polling(skip_pending=True)
