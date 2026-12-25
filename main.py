
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

BASE = 1.0
amount = BASE
profit = 0.0
wins = 0
losses = 0
stopped = False

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "مرحباً بك في مدير رأس المال\n"
        "الأوامر:\n/status - حالة الحساب\n/win - تسجيل ربح\n/loss - تسجيل خسارة\n/stop - إيقاف النظام"
    )

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"مبلغ الصفقة: {amount}$\n"
        f"الأرباح الصافية: {profit:.2f}$\n"
        f"الرابحة: {wins}\nالخاسرة: {losses}\n"
        f"الحالة: {'متوقف' if stopped else 'تجريبي'}"
    )

async def win(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global amount, profit, wins, losses
    if stopped:
        await update.message.reply_text("النظام متوقف.")
        return
    profit += amount * 0.8
    wins += 1
    amount = BASE
    await status(update, context)

async def loss(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global amount, profit, losses, stopped
    if stopped:
        await update.message.reply_text("النظام متوقف.")
        return
    profit -= amount
    losses += 1
    if amount == BASE:
        amount = 2.0
    else:
        stopped = True
    await status(update, context)

async def stop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global stopped
    stopped = True
    await update.message.reply_text("تم إيقاف النظام.")

app = Application.builder().token(os.environ["BOT_TOKEN"]).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("status", status))
app.add_handler(CommandHandler("win", win))
app.add_handler(CommandHandler("loss", loss))
app.add_handler(CommandHandler("stop", stop))
app.run_polling()
