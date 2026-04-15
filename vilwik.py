import telebot
from telebot import types
import wikipedia

# Wikipedia tilini o'zbek tiliga sozlash
wikipedia.set_lang("uz")

# Bot tokenini kiriting (main.py dagi token ishlatildi)
token = "8629580781:AAHOgv01OUHz8jVzk-qz2_kI0ujqKXgnICE"
bot = telebot.TeleBot(token)

@bot.message_handler(commands=["start"])
def start(message):
    markups = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    
    # Viloyatlar ro'yxati
    viloyatlar = [
        "Toshkent", "Andijon", "Fargʻona", "Namangan", 
        "Sirdaryo", "Jizzax", "Samarqand", "Buxoro", 
        "Navoiy", "Qashqadaryo", "Surxondaryo", "Xorazm", 
        "Qoraqalpogʻiston"
    ]
    
    # Tugmalarni yaratish
    buttons = [types.KeyboardButton(v) for v in viloyatlar]
    markups.add(*buttons)
    
    bot.send_message(
        message.chat.id, 
        "Salom! O'zbekistondagi biror viloyat nomini kiriting yoki pastdagi tugmalardan birini tanlang. Men sizga u haqida Vikipediadan ma'lumot topib beraman.", 
        reply_markup=markups
    )

@bot.message_handler(func=lambda message: True)
def send_wiki_info(message):
    query = message.text
    
    # Ma'lumot qidirilayotganida "yozmoqda..." statusini ko'rsatish
    bot.send_chat_action(message.chat.id, 'typing')
    
    try:
        # Qidiruv so'rovini optimallashtirish: agar viloyat nomi kiritilsa " viloyati" so'zini qo'shib qidiramiz
        search_query = query
        if "viloyat" not in query.lower() and query.lower() not in ["qoraqalpogiston", "qoraqalpogʻiston"]:
            search_query += " viloyati"
            
        # Ma'lumotni Wikipediadan olish
        summary = wikipedia.summary(search_query, sentences=10)
        
        # Olingan ma'lumotni foydalanuvchiga yuborish
        # Wikipedia havolasini ham qo'shib yuborish mumkin
        page = wikipedia.page(search_query)
        response = f"{summary}\n\nBatafsil: {page.url}"
        
        bot.send_message(message.chat.id, response)
        
    except wikipedia.exceptions.DisambiguationError as e:
        bot.send_message(message.chat.id, f"So'rovingiz bo'yicha bir nechta maqola topildi. Iltimos, aniqroq yozing. Masalan:\n{', '.join(e.options[:5])}")
    except wikipedia.exceptions.PageError:
        try:
            # Agar "viloyati" so'zi bilan topilmasa, to'g'ridan to'g'ri o'zini qidirib ko'ramiz
            summary = wikipedia.summary(query, sentences=10)
            page = wikipedia.page(query)
            response = f"{summary}\n\nBatafsil: {page.url}"
            bot.send_message(message.chat.id, response)
        except:
            bot.send_message(message.chat.id, "Kechirasiz, ushbu so'rov bo'yicha Wikipediadan ma'lumot topilmadi.")
    except Exception as e:
        bot.send_message(message.chat.id, "Kechirasiz, xatolik yuz berdi. Iltimos qaytadan urinib ko'ring yoki nomni to'g'ri yozganingizni tekshiring.")

if __name__ == "__main__":
    print("Bot ishga tushdi...")
    bot.infinity_polling()
