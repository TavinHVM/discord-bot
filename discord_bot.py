import discord
from discord.ext import commands
import requests
from dotenv import load_dotenv
import os

# Carrega variáveis do arquivo .env
load_dotenv()

# ==========================
# CONFIGS
# ==========================

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
WEBHOOK_URL = os.getenv("WEBHOOK_URL")
MY_ID = int(os.getenv("MY_ID"))

# ==========================

intents = discord.Intents.default()
intents.voice_states = True
intents.guilds = True

bot = commands.Bot(command_prefix='!', intents=intents)

# checks if the user is in a call
me_in_call = False


@bot.event
async def on_ready():
    global me_in_call

    print(f"{bot.user} conectado ao Discord!")

    # finds out if you are already in a call when the bot starts
    for guild in bot.guilds:
        member = guild.get_member(MY_ID)

        if member and member.voice and member.voice.channel:
            me_in_call = True
            print(f"Você já estava em: {member.voice.channel.name}")
            break

    print(f"me_in_call = {me_in_call}")


@bot.event
async def on_voice_state_update(member, before, after):
    global me_in_call

    # update your status
    if member.id == MY_ID:
        me_in_call = after.channel is not None
        print(f"Seu status mudou -> me_in_call = {me_in_call}")
        return

    # user connected to a call
    if before.channel is None and after.channel is not None:

        data = {
            "action": "joined",
            "user": str(member),
            "user_id": member.id,
            "channel": after.channel.name,
            "channel_id": after.channel.id,
            "me_in_call": me_in_call
        }

        print(f"✅ {member} entrou em {after.channel.name}")
        requests.post(WEBHOOK_URL, json=data)

    # user left a call
    elif before.channel is not None and after.channel is None:

        data = {
            "action": "left",
            "user": str(member),
            "user_id": member.id,
            "channel": before.channel.name,
            "channel_id": before.channel.id,
            "me_in_call": me_in_call
        }

        print(f"❌ {member} saiu de {before.channel.name}")
        requests.post(WEBHOOK_URL, json=data)


bot.run(DISCORD_TOKEN)