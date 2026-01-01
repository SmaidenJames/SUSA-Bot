import discord
from discord.ext import commands
from dotenv import load_dotenv
import os
import json
from datetime import datetime

# ---------------- ENV ----------------
load_dotenv()
token = os.getenv('DISCORD_TOKEN')

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

# ---------------- DATA ----------------
DATA_FILE = "time.json"

# Load or initialize time data
if not os.path.exists(DATA_FILE):
    data = {"date": "2030-01-01"}
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)
else:
    with open(DATA_FILE, "r") as f:
        data = json.load(f)


def get_date():
    return datetime.fromisoformat(data["date"])


# ---------------- COMMANDS ----------------
@bot.command()
async def date(ctx):
    """Send the current in-game date as a patriotic embed in the same channel"""
    current_date = get_date().strftime('%B %d, %Y')

    embed = discord.Embed(
        title="Hello Patriot 🇺🇸",
        description=f"The Current Time is:\n\n**{current_date} Eastern Standard Time**\n\nGoodday/Night!",
        color=discord.Color.red()
    )
    embed.set_footer(text=f"Requested by {ctx.author}", icon_url=ctx.author.display_avatar.url)

    await ctx.send(embed=embed)


# ---------------- EVENTS ----------------
@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")


# ---------------- RUN BOT ----------------
bot.run(token)