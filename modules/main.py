import os, re, sys, json, pytz, asyncio, requests, subprocess, random, tempfile
from pyrogram import Client, filters, idle
from pyrogram.errors.exceptions.bad_request_400 import StickerEmojiInvalid
from pyrogram.types.messages_and_media import message
from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup, Message, InputMediaPhoto
# .....,.....,.......,...,.......,....., .....,.....,.......,...,.......,.....,
import globals
from logs import logging
from html_handler import register_html_handlers
from drm_handler import register_drm_handlers
from text_handler import register_text_handlers
from features import register_feature_handlers
from upgrade import register_upgrade_handlers
from commands import register_commands_handlers
from settings import register_settings_handlers
from broadcast import register_broadcast_handlers
from youtube_handler import register_youtube_handlers
from authorisation import register_authorisation_handlers
from topic_handler import register_topic_handlers
from vars import API_ID, API_HASH, BOT_TOKEN, OWNER, CREDIT, AUTH_USERS, TOTAL_USERS, cookies_file_path
# .....,.....,.......,...,.......,....., .....,.....,.......,...,.......,.....,

# Initialize the bot — maximum upload speed configuration
bot = Client(
    "bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN,
    workdir=".",
    workers=32,                      # 32 concurrent MTProto workers (default=4)
    max_concurrent_transmissions=10, # 10 parallel file uploads/downloads at once
    sleep_threshold=60,              # wait up to 60s before sleeping on flood (default=10)
)

# .....,.....,.......,...,.......,....., .....,.....,.......,...,.......,.....,
keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("🎙️ Commands", callback_data="cmd_command")],
            [InlineKeyboardButton("💎 Features", callback_data="feat_command"), InlineKeyboardButton("⚙️ Settings", callback_data="setttings")],
            [InlineKeyboardButton("💳 Suscribation", callback_data="upgrade_command")],
            [InlineKeyboardButton(text="📞 Contact", url=f"tg://openmessage?user_id={OWNER}"), InlineKeyboardButton(text="🛠️ Repo", url="https://github.com/nikhilsainiop/saini-txt-direct")],
        ])      

@bot.on_message(filters.command("start"))
async def start(bot, m: Message):
    user_id = m.chat.id
    if user_id not in TOTAL_USERS:
        TOTAL_USERS.append(user_id)
    user = await bot.get_me()
    mention = user.mention
    if m.chat.id in AUTH_USERS:
        caption = (
            f"𝐇𝐞𝐥𝐥𝐨 𝐃𝐞𝐚𝐫 👋!\n\n"
            f"➠ 𝐈 𝐚𝐦 𝐚 𝐓𝐞𝐱𝐭 𝐃𝐨𝐰𝐧𝐥𝐨𝐚𝐝𝐞𝐫 𝐁𝐨𝐭\n\n"
            f"➠ Can Extract Videos & PDFs From Your Text File and Upload to Telegram!\n\n"
            f"➠ For Guide Use button - **✨ Commands** 📖\n\n"
            f"➠ 𝐌𝐚𝐝𝐞 𝐁𝐲 : [{CREDIT}](tg://openmessage?user_id={OWNER}) 🦁"
        )
    else:
        caption = (
            f"𝐇𝐞𝐥𝐥𝐨 **{m.from_user.first_name}** 👋!\n\n"
            f"➠ 𝐈 𝐚𝐦 𝐚 𝐓𝐞𝐱𝐭 𝐃𝐨𝐰𝐧𝐥𝐨𝐚𝐝𝐞𝐫 𝐁𝐨𝐭\n\n"
            f"➠ Can Extract Videos & PDFs From Your Text File and Upload to Telegram!\n\n"
            f"**You are currently using the free version.** 🆓\n"
            f"**Want to get started? Press /id**\n\n"
            f"💬 𝐂𝐨𝐧𝐭𝐚𝐜𝐭 : [{CREDIT}](tg://openmessage?user_id={OWNER}) to Get The Subscription ! 🔓\n"
        )
    await bot.send_photo(
        chat_id=m.chat.id,
        photo="https://iili.io/KuCBoV2.jpg",
        caption=caption,
        reply_markup=keyboard
    )
    
# .....,.....,.......,...,.......,....., .....,.....,.......,...,.......,.....,
@bot.on_callback_query(filters.regex("back_to_main_menu"))
async def back_to_main_menu(client, callback_query):
    user_id = callback_query.from_user.id
    first_name = callback_query.from_user.first_name
    caption = (
        f"𝐇𝐞𝐥𝐥𝐨 **{first_name}** 👋!\n\n"
        f"➠ 𝐈 𝐚𝐦 𝐚 𝐓𝐞𝐱𝐭 𝐃𝐨𝐰𝐧𝐥𝐨𝐚𝐝𝐞𝐫 𝐁𝐨𝐭\n\n"
        f"➠ Can Extract Videos & PDFs From Your Text File and Upload to Telegram!\n\n"
        f"╭────────⊰◆⊱────────╮\n"
        f"➠ 𝐌𝐚𝐝𝐞 𝐁𝐲 : [{CREDIT}](tg://openmessage?user_id={OWNER}) 💻\n"
        f"╰────────⊰◆⊱────────╯\n"
    )
    
    await callback_query.message.edit_media(
      InputMediaPhoto(
        media="https://envs.sh/GVI.jpg",
        caption=caption
      ),
      reply_markup=keyboard
    )
    await callback_query.answer()  

# .....,.....,.......,...,.......,....., .....,.....,.......,...,.......,.....,
# .....,.....,.......,...,.......,....., .....,.....,.......,...,.......,.....,

@bot.on_message(filters.command(["id"]))
async def id_command(client, message: Message):
    keyboard = InlineKeyboardMarkup([[InlineKeyboardButton(text="Send to Owner", url=f"tg://openmessage?user_id={OWNER}")]])
    chat_id = message.chat.id
    text = f"<blockquote expandable><b>The ID of this chat id is:</b></blockquote>\n`{chat_id}`"
    
    if str(chat_id).startswith("-100"):
        await message.reply_text(text)
    else:
        await message.reply_text(text, reply_markup=keyboard)

# .....,.....,.......,...,.......,....., .....,.....,.......,...,.......,.....,

@bot.on_message(filters.private & filters.command(["info"]))
async def info(bot: Client, update: Message):
    text = (
        f"╭────────────────╮\n"
        f"│✨ **Your Telegram Info**✨ \n"
        f"├────────────────\n"
        f"├🔹**Name :** `{update.from_user.first_name} {update.from_user.last_name if update.from_user.last_name else 'None'}`\n"
        f"├🔹**User ID :** {('@' + update.from_user.username) if update.from_user.username else 'None'}\n"
        f"├🔹**TG ID :** `{update.from_user.id}`\n"
        f"├🔹**Profile :** {update.from_user.mention}\n"
        f"╰────────────────╯"
    )    
    await update.reply_text(        
        text=text,
        disable_web_page_preview=True
    )

# .....,.....,.......,...,.......,....., .....,.....,.......,...,.......,.....,
@bot.on_message(filters.command(["logs"]))
async def send_logs(client: Client, m: Message):  # Correct parameter name
    try:
        with open("logs.txt", "rb") as file:
            sent = await m.reply_text("**📤 Sending you ....**")
            await m.reply_document(document=file)
            await sent.delete()
    except Exception as e:
        await m.reply_text(f"**Error sending logs:**\n<blockquote>{e}</blockquote>")

# .....,.....,.......,...,.......,....., .....,.....,.......,...,.......,.....,
@bot.on_message(filters.command(["reset"]))
async def restart_handler(_, m):
    if m.chat.id != OWNER:
        return
    else:
        await m.reply_text("𝐁𝐨𝐭 𝐢𝐬 𝐑𝐞𝐬𝐞𝐭𝐢𝐧𝐠...", True)
        os.execl(sys.executable, sys.executable, *sys.argv)

# .....,.....,.......,...,.......,....., .....,.....,.......,...,.......,.....,
@bot.on_message(filters.command("stop") & filters.private)
async def cancel_handler(client: Client, m: Message):
    if m.chat.id not in AUTH_USERS:
        print(f"User ID not in AUTH_USERS", m.chat.id)
        await bot.send_message(
            m.chat.id, 
            f"<blockquote>__**Oopss! You are not a Premium member**__\n"
            f"__**Please Upgrade Your Plan**__\n"
            f"__**Send me your user id for authorization**__\n"
            f"__**Your User id** __- `{m.chat.id}`</blockquote>\n\n"
        )
    else:
        if globals.processing_request:
            globals.cancel_requested = True
            await m.reply_text(
                "**🛑 STOP REQUEST RECEIVED**\n\n"
                "**Status:** Process will stop after the current file finishes downloading.\n\n"
                "**Note:** Cannot interrupt file mid-download. Please wait a moment...\n\n"
                "⏳ Waiting for current file to complete..."
            )
        else:
            await m.reply_text("**⚡ No active process to cancel.**")


#=================================================================

register_text_handlers(bot)
register_html_handlers(bot)
register_feature_handlers(bot)
register_settings_handlers(bot)
register_upgrade_handlers(bot)
register_commands_handlers(bot)
register_broadcast_handlers(bot)
register_youtube_handlers(bot)
register_authorisation_handlers(bot)
register_drm_handlers(bot)
register_topic_handlers(bot)
#==================================================================

def notify_owner():
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {
        "chat_id": OWNER,
        "text": "𝐁𝐨𝐭 𝐑𝐞𝐬𝐭𝐚𝐫𝐭𝐞𝐝 𝐒𝐮𝐜𝐜𝐞𝐬𝐬𝐟𝐮𝐥𝐥𝐲 ✅"
    }
    requests.post(url, data=data)

def reset_and_set_commands():
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/setMyCommands"

    # General users ke liye commands
    general_commands = [
        {"command": "start", "description": "✅ Check Alive the Bot"},
        {"command": "stop", "description": "🚫 Stop the ongoing process"},
        {"command": "id", "description": "🆔 Get Your ID"},
        {"command": "info", "description": "ℹ️ Check Your Information"},
        {"command": "cookies", "description": "📁 Upload YT Cookies"},
        {"command": "y2t", "description": "🔪 YouTube → .txt Converter"},
        {"command": "ytm", "description": "🎶 YouTube → .mp3 downloader"},
        {"command": "t2t", "description": "📟 Text → .txt Generator"},
        {"command": "t2h", "description": "🌐 .txt → .html Converter"},
        {"command": "json", "description": "🔄 JSON → .txt Link Converter"},
        {"command": "logs", "description": "👁️ View Bot Activity"},
        {"command": "history", "description": "📥 Tracked YT Download (auto-resume)"},
        {"command": "viewhistory", "description": "📜 View Download History"},
        {"command": "clearhistory", "description": "🗑️ Clear Download History"},
        {"command": "parsetopics", "description": "🔍 Preview Topics in TXT File"},
        {"command": "topicid", "description": "📌 Get Current Topic ID"},
    ]
    # Owner ke liye extra commands
    owner_commands = general_commands + [
        {"command": "broadcast", "description": "📢 Broadcast to All Users"},
        {"command": "broadusers", "description": "👨‍❤️‍👨 All Broadcasting Users"},
        {"command": "addauth", "description": "▶️ Add Authorisation"},
        {"command": "rmauth", "description": "⏸️ Remove Authorisation "},
        {"command": "users", "description": "👨‍👨‍👧‍👦 All Premium Users"},
        {"command": "reset", "description": "✅ Reset the Bot"},
        {"command": "allhistory", "description": "📜 View All Users History"},
        {"command": "resetallhistory", "description": "🗑️ Clear All History"},
    ]

    # General users ke liye set commands (scope default)
    requests.post(url, json={
        "commands": general_commands,
        "scope": {"type": "default"},
        "language_code": "en"
    })

    # Owner ke liye set commands (scope user)
    requests.post(url, json={
        "commands": owner_commands,
        "scope": {"type": "chat", "chat_id": OWNER},  # OWNER variable me chat id hona chahiye
        "language_code": "en"
    })
    
async def auto_resume_if_needed(bot_client):
    """On startup, check if there is an interrupted batch and resume it automatically."""
    try:
        from session_state import load_session, clear_session
        from download_history import get_history

        session = load_session()
        if not session:
            return

        file_hash   = session.get("file_hash")
        channel_id  = session.get("channel_id")
        b_name      = session.get("b_name", "")
        chat_id     = session.get("chat_id")
        user_id     = session.get("user_id")
        raw_text7   = session.get("raw_text7", str(channel_id))

        history = get_history()
        entry   = history.get_entry(file_hash)
        if not entry:
            print("[AutoResume] Stale session — no history entry, clearing.")
            clear_session()
            return

        links = entry.get("links", [])
        if not links:
            print("[AutoResume] Stale session — no links stored, clearing.")
            clear_session()
            return

        file_name    = entry.get("file_name", "batch")
        resume_index = history.get_resume_index(file_hash)

        print(f"[AutoResume] Resuming '{b_name}' from link #{resume_index + 1} → channel {channel_id}")

        # ── Set history override so drm_handler picks up the right state ─────
        import globals
        globals.history_override = {
            "file_hash":    file_hash,
            "is_resumable": True,
            "resume_index": resume_index,
            "b_name":       b_name,
            "channel_id":   channel_id,
            "raw_text7":    raw_text7,
        }

        # ── Write links to a temp file (drm_handler expects a real file) ─────
        tmp_path = os.path.join(
            os.path.dirname(__file__),
            f"_autoresume_{file_hash[:8]}.txt"
        )
        with open(tmp_path, "w", encoding="utf-8") as f:
            f.write("\n".join(links))

        # ── Minimal Message stand-in ──────────────────────────────────────────
        _tmp = tmp_path
        _chat_id = chat_id

        class _FakeChat:
            id = _chat_id

        class _FakeUser:
            id = user_id

        class _FakeDoc:
            file_name = file_name + ".txt"

        class _FakeMsg:
            chat      = _FakeChat()
            from_user = _FakeUser()
            document  = _FakeDoc()
            text      = None

            async def reply_text(self, text, *args, **kwargs):
                try:
                    return await bot_client.send_message(_chat_id, text)
                except Exception:
                    pass

            async def delete(self, *args, **kwargs):
                pass

            async def download(self):
                return _tmp

        # ── Notify the user ───────────────────────────────────────────────────
        try:
            await bot_client.send_message(
                chat_id,
                f"🔄 **Bot restarted! Auto-resuming your batch...**\n\n"
                f"📚 **Batch:** `{b_name}`\n"
                f"▶️ Continuing from link **#{resume_index + 1}** of **{len(links)}**\n"
                f"📡 **Channel:** `{channel_id}`\n\n"
                f"_Downloads resuming automatically — no action needed._"
            )
        except Exception as _ne:
            print(f"[AutoResume] Could not notify user: {_ne}")

        # ── Run the download ──────────────────────────────────────────────────
        from drm_handler import drm_handler
        try:
            await drm_handler(bot_client, _FakeMsg())
        except Exception as _re:
            print(f"[AutoResume] Error during resumed download: {_re}")
            try:
                await bot_client.send_message(chat_id, f"❌ Auto-resume error: {_re}")
            except Exception:
                pass

        # ── Cleanup temp file ─────────────────────────────────────────────────
        try:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
        except Exception:
            pass

    except Exception as _e:
        print(f"[AutoResume] Unexpected error: {_e}")


async def _run():
    async with bot:
        await auto_resume_if_needed(bot)
        await idle()


if __name__ == "__main__":
    reset_and_set_commands()
    notify_owner()
    asyncio.run(_run())
