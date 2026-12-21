import os
import telebot
from telebot import types

TOKEN = os.environ.get("BOT_TOKEN", "8877138777:AAF2x44gis9csm5fmDnxGeLnYcrP4OEKe7c")
bot = telebot.TeleBot(TOKEN, parse_mode="HTML")

KB = types.ReplyKeyboardMarkup(resize_keyboard=True)
KB.row(types.KeyboardButton("💻 سوفت وير وفك أقفال"), types.KeyboardButton("🔧 هارد وير وبوردة"))
KB.row(types.KeyboardButton("📱 شاشات وآيفون / سامسونج"), types.KeyboardButton("🎙️ مايكات وسماعات وبطاريات"))
KB.row(types.KeyboardButton("♻️ فرمتة وفرمتة عن بُعد"), types.KeyboardButton("🔥 الصيانة والأسعار والعروض"))

REPLIES = {
    "💻 سوفت وير وفك أقفال": "💻 <b>سوفت وير وفك أقفال</b>\nتعريب، تحديث أنظمة، إصلاح تهنيج، وفك أقفال مدعومة.",
    "🔧 هارد وير وبوردة": "🔧 <b>هارد وير وبوردة</b>\nصيانة شحن وباور، فحص أعطال الماء والسقوط، وتغيير فلاتات.",
    "📱 شاشات وآيفون / سامسونج": "📱 <b>شاشات وآيفون / سامسونج</b>\nتغيير شاشات وفحص تاتش وبصمة لكل الموديلات المتاحة.",
    "🎙️ مايكات وسماعات وبطاريات": "🎙️ <b>مايكات وسماعات وبطاريات</b>\nتغيير مايك، سماعة مكالمات/جرس، وبطاريات حسب التوفر.",
    "♻️ فرمتة وفرمتة عن بُعد": "♻️ <b>فرمتة وفرمتة عن بُعد</b>\nضبط مصنع نظيف + دعم/فرمتة عن بُعد لبعض الحالات بعد الفحص.",
    "🔥 الصيانة والأسعار والعروض": "🔥 <b>الصيانة والأسعار والعروض</b>\nفحص مبدئي وتسعير واضح قبل التنفيذ + عروض اليوم.",
}

@bot.message_handler(commands=["start"])
def start(m):
    txt = (
        "★ M̶o̶h̶a̶m̶e̶d̶ ̶A̶l̶i̶ | M̶o̶b̶i̶l̶e̶ D̶o̶c̶t̶o̶r̶★\n"
        "━━━━━━━━━━━━━━━━━━━━\n"
        "اختر القسم المطلوب من الأزرار بالأسفل:"
    )
    bot.send_message(m.chat.id, txt, reply_markup=KB)

@bot.message_handler(func=lambda m: (m.text or "").strip() in REPLIES)
def handle_btns(m):
    t = (m.text or "").strip()
    bot.reply_to(m, REPLIES[t], reply_markup=KB)

bot.infinity_polling(skip_pending=True)
