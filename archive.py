import os
import asyncio
import json
from telethon import TelegramClient, events

# جلب البيانات من إعدادات السيرفر
API_ID = int(os.getenv('API_ID', '0'))
API_HASH = os.getenv('API_HASH', '')
BOT_TOKEN = os.getenv('BOT_TOKEN', '')
DB_FILE = 'db_archive.json'

def load_db():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def save_db(data):
    with open(DB_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

db = load_db()
client = TelegramClient('bot_session', API_ID, API_HASH).start(bot_token=BOT_TOKEN)

@client.on(events.NewMessage(pattern='/add (.+)'))
async def add_item(event):
    try:
        parts = event.pattern_match.group(1).replace('،', ',').split(',')
        name = parts[0].strip().lower()
        link = parts[1].strip()
        db[name] = link
        save_db(db)
        await event.reply(f"✅ تم الحفظ في الأرشيف: **{name}**")
    except:
        await event.reply("⚠️ استخدم: `/add اسم ، رابط`")

@client.on(events.NewMessage)
async def auto_reply(event):
    if event.text.startswith('/') or event.is_reply: return
    query = event.text.strip().lower()
    if query in db:
        msg = await event.reply(f"🎬 تفضل الرابط:\n{db[query]}")
        await asyncio.sleep(60)
        await msg.delete()

print("🚀 Bot is running!")
client.run_until_disconnected()
