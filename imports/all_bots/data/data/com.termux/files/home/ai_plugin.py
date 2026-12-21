import os
import re

def get_dev_user() -> str:
    return (os.environ.get("DEV_USERNAME") or "Mido_Boss1").lstrip("@")

def dev_footer() -> str:
    return f"\n\n🛠 المطور: @{get_dev_user()}"

def generate_ai_reply(prompt: str, user_name: str = "") -> str:
    text = (prompt or "").strip()
    low = text.lower()
    greeting = f"يا {user_name}، " if user_name else ""

    if not text:
        return f"{greeting}اكتب سؤالك أو الفكرة اللي في دماغك وهرد عليك بأوضح شكل." + dev_footer()

    if any(k in low for k in ["ازيك", "عامل ايه", "سلام", "hello", "hi", "اهلا"]):
        return (
            f"أهلاً {greeting}منور! قولي محتاج إيه دلوقتي: "
            "شرح كود، صياغة رسالة، فكرة بوت، ولا تلخيص؟"
            + dev_footer()
        )

    if any(k in low for k in ["بوت", "bot", "telebot", "termux", "python", "بايثون"]):
        return (
            "الخلاصة في شغل البوتات والبايثون:\n"
            "• افصل الهاندلرز في موديولات صغيرة عشان الإزاحة متبوظش.\n"
            "• خزّن التوكن والمتغيرات في .env بدل الكود.\n"
            "• راقب اللوج بـ tail -f bot.log قبل أي تعديل.\n"
            "ابعت السطر أو الخطأ اللي واقف معاك وأظبطهولك."
            + dev_footer()
        )

    if any(k in low for k in ["لخص", "ملخص", "شرح", "اشرح"]):
        return (
            f"فكرة الشرح/التلخيص لـ «{text[:80]}»:\n"
            "1. الفكرة الأساسية في سطر واحد.\n"
            "2. أهم 3 نقط لازم تركز عليهم.\n"
            "3. مثال عملي سريع للتطبيق.\n"
            "لو بعت النص كامل هطلعلك الخلاصة على طول."
            + dev_footer()
        )

    if re.search(r"[\d\+\-\*\/\(\)\=]{3,}", text):
        return (
            "لو دي مسألة أو معادلة، اكتبها بصيغة واضحة زي 25 * 4 + 10 "
            "أو حدد المطلوب بالظبط عشان أحسبها وأشرح الخطوات."
            + dev_footer()
        )

    return (
        f"{greeting}وصلت رسالتك: «{text[:120]}».\n"
        "عشان أطلعلك رد أدق، قولي عايزها:\n"
        "• إجابة مباشرة ومختصرة\n"
        "• خطوات عملية للتنفيذ\n"
        "• صياغة جاهزة للنسخ والنشر"
        + dev_footer()
    )

def handle_ai_text(prompt: str, user_name: str = "") -> str:
    return generate_ai_reply(prompt, user_name)

def register_ai_handlers(bot):
    @bot.message_handler(commands=["ai", "ask"])
    def ai_command(message):
        parts = (message.text or "").split(maxsplit=1)
        prompt = parts[1] if len(parts) > 1 else ""
        name = message.from_user.first_name if message.from_user else ""
        bot.reply_to(message, generate_ai_reply(prompt, name))

    @bot.message_handler(func=lambda m: bool(m.text) and not m.text.startswith("/"))
    def ai_fallback(message):
        name = message.from_user.first_name if message.from_user else ""
        bot.reply_to(message, generate_ai_reply(message.text, name))

# === ENSURE_RE_RUNTIME ===
import re as _re
if 're' not in globals():
    globals()['re'] = _re
