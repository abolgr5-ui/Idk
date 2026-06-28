from pyrogram import Client, filters
import random

app = Client(
    "replybot",
    api_id="31222889",
    api_hash="e84284583b7178ff62c7c93528061bb3",
    bot_token="8673822014:AAFYGjvXN8IP4TDoGqluBbHzjm54T6dkJC0"
)

replies = ["😈", "💀", "😂", "👀", "🔥", "🗿"]

@app.on_message(filters.group)
def auto_reply(client, message):
    message.reply(random.choice(replies))

print("BOT STARTED")
app.run()

