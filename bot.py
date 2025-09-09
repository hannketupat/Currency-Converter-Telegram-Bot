import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

FIXER_API_KEY = "5973966c2e488815508efeb8743844ad"

TELEGRAM_BOT_TOKEN = "7731053204:AAG76AY1f07VcWJVS4NQp0ug8NHv1ooLaeE"

def convert_currency(amount, to_currency):
    url = f"http://data.fixer.io/api/latest?access_key={FIXER_API_KEY}&symbols=IDR,{to_currency}&base=EUR"
    response = requests.get(url)
    data = response.json()

    if not data.get("success", False):
        return "Gagal mengambil data kurs. Cek kembali API key dan permintaan."

    rates = data["rates"]
    try:
        idr_rate = rates["IDR"]
        target_rate = rates[to_currency]
        eur_amount = float(amount) / idr_rate
        converted = eur_amount * target_rate
        return f"{amount} IDR = {converted:.2f} {to_currency}"
    except:
        return "Gagal mengkonversi mata uang."

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (
        "Selamat datang di Bot Konversi Mata Uang milik hann!\n\n"
        " Silahkan gunakan perintah dibawah ini:\n"
        "/usd [jumlah] - Konversi ke Dolar Amerika\n"
        "/eur [jumlah] - Konversi ke Euro\n"
        "/yen [jumlah] - Konversi ke Yen Jepang\n"
        "/gbp [jumlah] - Konversi ke Poundsterling\n\n"
        "Contoh: /usd 10000"
    )
    await update.message.reply_text(msg)

# Perintah konversi
async def usd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    amount = get_amount_argument(context)
    result = convert_currency(amount, "USD")
    await update.message.reply_text(result)

async def eur(update: Update, context: ContextTypes.DEFAULT_TYPE):
    amount = get_amount_argument(context)
    result = convert_currency(amount, "EUR")
    await update.message.reply_text(result)

async def yen(update: Update, context: ContextTypes.DEFAULT_TYPE):
    amount = get_amount_argument(context)
    result = convert_currency(amount, "JPY")
    await update.message.reply_text(result)

async def gbp(update: Update, context: ContextTypes.DEFAULT_TYPE):
    amount = get_amount_argument(context)
    result = convert_currency(amount, "GBP")
    await update.message.reply_text(result)

# Ambil jumlah angka dari argumen
def get_amount_argument(context):
    try:
        return float(context.args[0])
    except:
        return 0

# Main function
if __name__ == '__main__':
    app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("usd", usd))
    app.add_handler(CommandHandler("eur", eur))
    app.add_handler(CommandHandler("yen", yen))
    app.add_handler(CommandHandler("gbp", gbp))

    print("Bot sedang berjalan...")
    app.run_polling()
