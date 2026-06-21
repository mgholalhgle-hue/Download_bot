import os
from telegram.ext import ApplicationBuilder, CommandHandler
from flask import Flask
from threading import Thread

# التوكن الخاص ببوتك
TOKEN = '8902702577:AAFaIujtktXdEsq-eelSVGURwNp7CmL44V0'

app = Flask(__name__)
@app.route('/')
def home(): return "البوت شغال 24 ساعة!"
def run(): app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))

async def start(update, context):
    await update.message.reply_text("أهلاً، البوت يعمل الآن من السحابة!")

if __name__ == '__main__':
    Thread(target=run).start()
    app_bot = ApplicationBuilder().token(TOKEN).build()
    app_bot.add_handler(CommandHandler("start", start))
    app_bot.run_polling()
