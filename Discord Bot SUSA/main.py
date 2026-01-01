import discord
from discord.ext import commands, tasks
import logging
from dotenv import load_dotenv
import os
import json
from datetime import datetime, timedelta

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)
# ---------------- EVENTS ----------------
@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    if not advance_time.is_running():
        advance_time.start()

bot.run(token, log_handler=handler, log_level=logging.DEBUG)
# ---------------- CONFIG ----------------

CHANNEL_ID = 1454303214655635744
ADMIN_ROLE = "Partner"

DATA_FILE = "time.json"
DAYS_PER_IRL_DAY = 52

# ---------------- DATA ----------------

def load_data():
    if not os.path.exists(DATA_FILE):
        return {
            "date": "2030-01-01",
            "frozen": False
        }
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

data = load_data()

def get_date():
    return datetime.fromisoformat(data["date"])

def set_date(new_date):
    data["date"] = new_date.isoformat()
    save_data(data)
# ---------------- TIME LOOP ----------------
@tasks.loop(hours=24)
async def advance_time():
    if data["frozen"]:
        return

    channel = bot.get_channel(CHANNEL_ID)
    if not channel:
        return

    new_date = get_date() + timedelta(days=DAYS_PER_IRL_DAY)
    set_date(new_date)

    await channel.send(
        "📅 **OFFICIAL TIME NOTICE**\n\n"
        f"**In-Game Date:** {new_date.strftime('%B %d, %Y')}\n"
        "⏱️ *1 IRL day = 52 in-game days*\n"
        "— Office of the National Timekeeper"
    )
    # ---------------- HELPERS ----------------
    def is_timekeeper(ctx):
        return any(role.name == ADMIN_ROLE for role in ctx.author.roles)
    # ---------------- COMMANDS ----------------
    @bot.command()
    async def date(ctx):
        await ctx.send(f"📅 Current In-Game Date: **{get_date().strftime('%B %d, %Y')}**")

    @bot.command()
    async def setdate(ctx, date_str: str):
        try:
            new_date = datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            await ctx.send("❌ Invalid format. Use **YYYY-MM-DD**.")
            return

        set_date(new_date)

        channel = bot.get_channel(CHANNEL_ID)
        if channel:
            await channel.send(
                "🛠️ **RP DATE UPDATED**\n\n"
                f"New In-Game Date: **{new_date.strftime('%B %d, %Y')}**\n"
                f"Set by: {ctx.author.mention}"
            )

    @bot.command()
    async def freeze(ctx):
        if not is_timekeeper(ctx):
            await ctx.send("❌ You lack authority to freeze time.")
            return

        data["frozen"] = True
        save_data(data)
        await ctx.send("⏸️ **Time has been frozen.**")

    @bot.command()
    async def unfreeze(ctx):
        if not is_timekeeper(ctx):
            await ctx.send("❌ You lack authority to resume time.")
            return

        data["frozen"] = False
        save_data(data)
        await ctx.send("▶️ **Timekeeping resumed.**")

