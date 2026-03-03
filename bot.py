from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = '8541197189:AAHfBDdPLiXNh3iAdnnQFzac-u-kZIJahgk'

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Salam 👋 Mən FERMER AI-yəm 🍒\nBudama üçün /budama yaz.")

async def budama(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Budama sistemi seç:\n"
        "1️⃣ Mərkəzi Lider\n"
        "2️⃣ KGB\n"
        "3️⃣ Vase\n"
        "4️⃣ UFO\n"
        "5️⃣ Step Leader"
    )

async def praktika(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Budama praktikası tezliklə aktiv olacaq 🎮")

async def calaqalti(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Calaqaltılar:\n"
        "Gisela 6 – zəif güc\n"
        "MaxMa 14 – orta güc\n"
        "Krymsk 6 – orta-güclü"
    )

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("budama", budama))
app.add_handler(CommandHandler("praktika", praktika))
app.add_handler(CommandHandler("calaqalti", calaqalti))

app.run_polling()
