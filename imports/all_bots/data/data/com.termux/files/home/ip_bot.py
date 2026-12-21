import re
import telebot
import requests

TOKEN = "9191648792:AAHY1csxEoK4bnAce6q9pn0hijbsTfgyjUg"
bot = telebot.TeleBot(TOKEN)

IP_RE = re.compile(r"^(?:\d{1,3}\.){3}\d{1,3}$")

@bot.message_handler(commands=["start"])
def handle_start(message):
    bot.reply_to(message, "أهلاً بك! ابعت أي عنوان IP (مثل 101.47.4.254) لجلب معلوماته.")

@bot.message_handler(func=lambda m: True)
def handle_ip(message):
    ip = (message.text or "").strip()
    print(f"وصل: {ip}", flush=True)

    if not IP_RE.match(ip):
        bot.reply_to(message, "من فضلك ابعت عنوان IP صحيح مثل: 101.47.4.254")
        return

    # 1. ip-api.com
    try:
        res = requests.get(f"http://ip-api.com/json/{ip}", timeout=6).json()
        if res.get("status") == "success":
            info = (
                f"الدولة: {res.get('country')}\n"
                f"المدينة: {res.get('city')}\n"
                f"المزود: {res.get('isp')}\n"
                f"المنظمة: {res.get('org')}\n"
                f"الإحداثيات: {res.get('lat')}, {res.get('lon')}"
            )
            bot.reply_to(message, info)
            return
    except Exception as e:
        print(f"ip-api فشل: {e}", flush=True)

    # 2. ipinfo.io
    try:
        r2 = requests.get(f"https://ipinfo.io/{ip}/json", timeout=6).json()
        if "ip" in r2 and not r2.get("bogon"):
            info = (
                f"الدولة: {r2.get('country')}\n"
                f"المدينة: {r2.get('city')}\n"
                f"المزود/المنظمة: {r2.get('org')}\n"
                f"الإحداثيات: {r2.get('loc', '')}"
            )
            bot.reply_to(message, info)
            return
    except Exception as e2:
        print(f"ipinfo فشل: {e2}", flush=True)

    # 3. ipwho.is
    try:
        r3 = requests.get(f"https://ipwho.is/{ip}", timeout=6).json()
        if r3.get("success"):
            conn = r3.get("connection") or {}
            info = (
                f"الدولة: {r3.get('country')}\n"
                f"المدينة: {r3.get('city')}\n"
                f"المزود: {conn.get('isp')}\n"
                f"المنظمة: {conn.get('org')}\n"
                f"الإحداثيات: {r3.get('latitude')}, {r3.get('longitude')}"
            )
            bot.reply_to(message, info)
            return
    except Exception as e3:
        print(f"ipwho فشل: {e3}", flush=True)

    bot.reply_to(message, "تعذر الاتصال بمصادر بيانات الـ IP حالياً، جرّب VPN أو غيّر الشبكة.")

print("تم التشغيل بنجاح...", flush=True)
bot.infinity_polling()
