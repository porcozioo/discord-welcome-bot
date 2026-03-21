import os
import discord
from discord.ext import commands

# Intents
intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# ID CANALI
WELCOME_CHANNEL = 802996529693720627
PRESENTAZIONI_CHANNEL = 821129470668308482
GET_VERIFIED_CHANNEL = 1316438524760821840


@bot.event
async def on_ready():
    print(f"Bot connesso come {bot.user}")


@bot.event
async def on_member_join(member):
    channel = bot.get_channel(WELCOME_CHANNEL)

    if channel is None:
        print("Canale welcome non trovato!")
        return

    message = f"""
🚨 **NUOVA RECLUTA IDENTIFICATA**

Benvenuto {member.mention}!

🪖 **Vuoi combattere per i Warden?**
Presentati subito qui:
→ <#{PRESENTAZIONI_CHANNEL}>

🌐 **Se sei un ambasciatore di un altro clan Warden:**
Procedi alla verifica:
→ <#{GET_VERIFIED_CHANNEL}>

────────────────────

🇬🇧 **ENGLISH**

Welcome {member.mention}!

This Discord is dedicated to **ITA Warden Loyalists (Able Server)**.

• Italian player? Introduce yourself:
→ <#{PRESENTAZIONI_CHANNEL}>

• Clan ambassador? Get verified here:
→ <#{GET_VERIFIED_CHANNEL}>
"""

    await channel.send(message)


# AVVIO BOT (token da Railway)
bot.run(os.getenv("TOKEN"))
