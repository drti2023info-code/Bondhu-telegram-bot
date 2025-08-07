import openai from telegram.ext import Updater, MessageHandler, Filters

Replace with your actual keys

openai.api_key = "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" TELEGRAM_TOKEN = "8283071015:AAHXPvGSHSoVAEWq0aQrcuKDUpIs_zDxUks"

def handle_message(update, context): user_text = update.message.text

try:
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a supportive, friendly Bengali-speaking friend. Always respond in a warm and helpful tone."},
            {"role": "user", "content": user_text}
        ]
    )

    reply = response['choices'][0]['message']['content']
    update.message.reply_text(reply)

except Exception as e:
    update.message.reply_text("দুঃখিত, এখনই উত্তর দেওয়া সম্ভব হচ্ছে না। পরে আবার চেষ্টা করুন।")
    print("Error:", e)

def main(): updater = Updater(TELEGRAM_TOKEN, use_context=True) dp = updater.dispatcher

dp.add_handler(MessageHandler(Filters.text & ~Filters.command, handle_message))

print("🤖 BONDHU bot is running on Telegram...")
updater.start_polling()
updater.idle()

if name == 'main': main()

                              
