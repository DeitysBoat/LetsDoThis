import discord
from discord.ext import commands, tasks
import datetime
import asyncio

TOKEN = "YOUR_BOT_TOKEN_HERE"
CHANNEL_ID = 123456789012345678  # replace with the channel ID where images should be sent

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

# Map days of the week to images
day_images = {
    0: "https://example.com/monday.png",     # Monday
    1: "https://example.com/tuesday.png",    # Tuesday
    2: "https://example.com/wednesday.png",  # Wednesday
    3: "https://example.com/thursday.png",   # Thursday
    4: "https://example.com/friday.png",     # Friday
    5: "https://example.com/saturday.png",   # Saturday
    6: "https://example.com/sunday.png"      # Sunday
}

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    send_daily_image.start()  # start the task when bot is ready


@tasks.loop(minutes=1)
async def send_daily_image():
    """Check every minute, send image if it's 9:00 AM."""
    now = datetime.datetime.now()
    if now.hour == 9 and now.minute == 0:
        channel = bot.get_channel(CHANNEL_ID)
        if channel:
            today = now.weekday()  # Monday=0, Sunday=6
            image_url = day_images.get(today, None)
            if image_url:
                await channel.send(image_url)


@send_daily_image.before_loop
async def before_send_daily_image():
    # Wait until the bot is fully ready
    await bot.wait_until_ready()

bot.run(TOKEN)
