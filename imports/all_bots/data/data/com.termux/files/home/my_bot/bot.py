import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

QUIZZES = [
    (
        "س 1 (Python): إيه ناتج:\na=[1,2]; b=a; b.append(3); print(a)",
        "الجواب: [1, 2, 3]"
    ),
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أهلاً بك في Roks Hub\n"
        "1. Services & Orders\n"
        "2. Courses & Guides\n"
        "ابعت /quiz لسؤال برمجي أو /help للأوامر."
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("/start - القائمة الرئيسية\n/quiz - سؤال برمجي\n/help - المساعدة")

async def quiz_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q, a = QUIZZES[0]
    await update.message.reply_text(f"{q}\n{a}")

async def menu_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (update.message.text or "").strip()
    if msg.startswith("1."):
        await update.message.reply_text("قسم الخدمات والطلبات: تواصل مع الإدارة لتفاصيل الطلب.")
    elif msg.startswith("2."):
        await update.message.reply_text("قسم الكورسات والشروحات: اختر المسار المطلوب أو ابعت /quiz.")
    else:
        await update.message.reply_text("استخدم /start أو /quiz أو /help.")

def main():
    token = os.environ.get("BOT_TOKEN", "").strip()
    if not token or token == "ضع_التوكن_الجديد_هنا":
        raise RuntimeError("ضع التوكن الجديد في BOT_TOKEN أولاً.")
    app = ApplicationBuilder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("quiz", quiz_cmd))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, menu_reply))
    app.run_polling()

if __name__ == "__main__":
    main()
