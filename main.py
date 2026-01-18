from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8197516313:AAFwYztwjlHUv-KDa5w1EOWpIrX5mcL5GtE"
CANAL_ID = -1003610239816
FED_NAME = "MD3 BOT 🎮⚽️"

vagas = {
    "GK": 2,
    "ZAG": 6,
    "VOL": 4,
    "MEI": 2,
    "ST": 4
}

listas = {pos: [] for pos in vagas}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = f"🤖 *{FED_NAME}*\n\nEscolha sua posição:"
    botoes = [[InlineKeyboardButton(pos, callback_data=pos)] for pos in vagas]
    await update.message.reply_text(texto, reply_markup=InlineKeyboardMarkup(botoes), parse_mode="Markdown")

async def escolher(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    pos = query.data
    nome = query.from_user.first_name

    if nome in listas[pos]:
        await query.answer("Você já está nessa posição.")
        return

    if len(listas[pos]) >= vagas[pos]:
        await query.answer("❌ Posição cheia.")
        return

    listas[pos].append(nome)
    await query.answer("✅ Entrou na lista!")

    texto = f"📋 *LISTA OFICIAL – {FED_NAME}*\n\n"
    for p in vagas:
        texto += f"*{p}* ({len(listas[p])}/{vagas[p]}):\n"
        for n in listas[p]:
            texto += f"• {n}\n"
        texto += "\n"

    await context.bot.send_message(chat_id=CANAL_ID, text=texto, parse_mode="Markdown")

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(escolher))
    app.run_polling()

if __name__ == "__main__":
    main()
