import os
from pyrogram import Client, filters

# ये वैल्यूज़ आप Render की Settings में भरेंगे
API_ID = int(os.environ.get("API_ID"))
API_HASH = os.environ.get("API_HASH")
BOT_TOKEN = os.environ.get("BOT_TOKEN")

bot = Client("my_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

@bot.on_message(filters.private & filters.text)
async def download_forward(client, message):
    if "t.me/c/" in message.text: # प्राइवेट चैनल लिंक
        await message.reply("⚡ Processing... Please wait.")
        try:
            # यह फाइल को सर्वर पर डाउनलोड करेगा और आपको भेज देगा
            file_path = await client.download_media(message.text)
            await client.send_document(message.chat.id, document=file_path)
            os.remove(file_path) # सर्वर की मेमोरी खाली करने के लिए डिलीट करें
        except Exception as e:
            await message.reply(f"❌ Error: {e}")
    else:
        await message.reply("👋 Send me a Private Channel message link!")

bot.run()
