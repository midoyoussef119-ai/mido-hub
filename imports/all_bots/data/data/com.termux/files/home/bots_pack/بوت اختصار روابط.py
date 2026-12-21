import telebot,requests
tok = input(" ENTAR TOKEN : ")
bot = telebot.TeleBot(tok)
@bot.message_handler(commands=["start"])
def start(message):
    fr = message.from_user.first_name
    bot.send_message(
        chat_id=message.chat.id , 
        text=f"""
Hi {fr}
==============
اهلا بك في بوت اختصار روابط 
فقط قم بارسال رابط الخاص بك 
==============
By  : @IIIT5
    """ ,
    )
@bot.message_handler(func=(lambda message:True))
def name(message):
    url = requests.get(f"https://apis.clouduz.ru/api/api29.php?url={message.text}").json()
    try:
        bot.send_message(
            chat_id=message.chat.id,
            text=url["shortenedUrl"])
    except: bot.send_message(
        chat_id= message.chat.id,
        text="Error"
    )
bot.polling()
