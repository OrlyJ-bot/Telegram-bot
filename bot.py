## bot.py
from telegram import Update, ChatPermissions
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, CallbackContext
import random
import asyncio
from datetime import datetime, timedelta

# ---------- BOT TOKEN ----------
TOKEN = "8361938017:AAF2vUsm22qC53zRPRDRu0-ig-K4QP5xSKw"  # Fake token, replace with real one

# ---------- WELCOME MESSAGES ----------
welcome_message = (
    "🔥 Welcome @{} to the friekier pit! 🔥\n"
    "Obey the rules or get **eaten**.\n"
    "Ladies here **eat fare** and even swallow video call money.\n"
    "Disrespect me or the rules, and you’ll regret it. 😈"
)

# ---------- GROUP RULES ----------
rules_text = (
    "1. No spam, scam links, or unrelated advertisements.\n"
    "2. Respect all members. No harassment, bullying, or hate speech.\n"
    "3. Explicit content is allowed, but do not force anyone to participate. Consent is key.\n"
    "4. Admins have final say. Do not argue with decisions.\n"
    "5. Avoid flooding the chat with repetitive text.\n"
    "6. Don't send fare to this slut, send Uber/Bolt if necessary.\n"
    "7. If any lady/man eats your fare, provide evidence and they will be banned.\n"
    "8. Violating rules may lead to mute, ban, or removal from the group. 🚨"
)

# ---------- START MESSAGE ----------
start_message = (
    "😈 SLUTASS ACTIVATED\n\n"
    "I run this filthy pit with zero mercy.\n"
    "I **eat rule breakers**, chew up pathetic excuses, and swallow bans like a horny slut swallowing cum.\n\n"
    "Any message begging for a video call? I **devour your balls**, fuck your stay in this group. VC, vc, Vcall, vdcall, video call? I **eat you raw**.\n"
    "This group is for real hookups and soul-searching sluts only.\n"
    "No scam, no weak-ass fools.\n\n"
    "Gents, if you wanna see naked sluts touching their wet pussies, don’t pay a cent — Google Xvideos, you horny bastard, there’s plenty free.\n\n"
    "Type /rules if you wanna survive.\n"
    "Stay horny, stay nasty, and get **eaten alive**. 🔥"
)

# ---------- MESSAGE TRACKING ----------
user_last_message = {}

# ---------- HELPER FUNCTIONS ----------
async def is_admin(update: Update):
    user_id = update.message.from_user.id
    chat = update.effective_chat
    member = await chat.get_member(user_id)
    return member.status in ["administrator", "creator"]

# ---------- COMMAND HANDLERS ----------
async def start(update: Update, context: CallbackContext):
    await update.message.reply_text(start_message)

async def rules(update: Update, context: CallbackContext):
    await update.message.reply_text(rules_text)

async def welcome(update: Update, context: CallbackContext):
    for member in update.message.new_chat_members:
        if member.is_bot:
            continue
        await update.message.reply_text(welcome_message.format(member.first_name))

# ---------- MESSAGE HANDLERS ----------
async def anti_links_vc(update: Update, context: CallbackContext):
    msg = update.message
    user_id = msg.from_user.id

    # ---------- ANTI FLOOD ----------
    now = datetime.now()
    last_time = user_last_message.get(user_id)
    if last_time and (now - last_time) < timedelta(seconds=1):
        await msg.delete()
        await context.bot.send_message(msg.chat.id, f"{msg.from_user.first_name}, freak, no spamming! 😈")
        return
    user_last_message[user_id] = now

    # ---------- ANTI LINKS (admins exempt) ----------
    if msg.entities and not await is_admin(update):
        for entity in msg.entities:
            if entity.type in ["url", "text_link"]:
                await msg.delete()
                await context.bot.send_message(
                    msg.chat.id,
                    f"{msg.from_user.first_name}, freak, links are forbidden! Only horny admins and the owner get away with that. 😈"
                )
                break

    # ---------- ANTI VIDEO CALL REQUEST (SILENT DELETE) ----------
    vc_keywords = ["vc", "VC", "video call", "Vç",  "videocall", "tunyonge",  "video calls",  "Videos",  "videos", "mautamu", "video", "vidcall"]
    text = msg.text or ""
    if any(k.lower() in text.lower() for k in vc_keywords):
        if not await is_admin(update):  # admins/owner bypass
            await msg.delete()
            return

# ---------- ADMIN COMMANDS ----------
async def mute(update: Update, context: CallbackContext):
    if not update.message.reply_to_message:
        await update.message.reply_text("Reply to a user to mute them.")
        return
    user = update.message.reply_to_message.from_user
    await update.message.chat.restrict_member(user.id, permissions=ChatPermissions(can_send_messages=False))
    await update.message.reply_text(f"{user.first_name} has been muted. 😈")

async def unmute(update: Update, context: CallbackContext):
    if not update.message.reply_to_message:
        await update.message.reply_text("Reply to a user to unmute them.")
        return
    user = update.message.reply_to_message.from_user
    await update.message.chat.restrict_member(user.id, permissions=ChatPermissions(can_send_messages=True))
    await update.message.reply_text(f"{user.first_name} has been unmuted. 😈")

async def ban(update: Update, context: CallbackContext):
    if not update.message.reply_to_message:
        await update.message.reply_text("Reply to a user to ban them.")
        return
    user = update.message.reply_to_message.from_user
    await update.message.chat.ban_member(user.id)
    await update.message.reply_text(f"{user.first_name} has been banned. 😈")

async def unban(update: Update, context: CallbackContext):
    if not context.args:
        await update.message.reply_text("Provide the user_id to unban.")
        return
    user_id = int(context.args[0])
    await update.message.chat.unban_member(user_id)
    await update.message.reply_text(f"User {user_id} has been unbanned. 😈")

# ---------- MAIN ----------
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("rules", rules))
    app.add_handler(CommandHandler("mute", mute))
    app.add_handler(CommandHandler("unmute", unmute))
    app.add_handler(CommandHandler("ban", ban))
    app.add_handler(CommandHandler("unban", unban))

    app.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome))
    app.add_handler(MessageHandler(filters.ALL, anti_links_vc))

    app.run_polling()

if __name__ == "__main__":
    main()