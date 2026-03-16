import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

CHANNEL_ID = 802996529693720627

@bot.event
async def on_ready():
    print(f"Bot connesso come {bot.user}")

@bot.event
async def on_member_join(member):
    channel = bot.get_channel(CHANNEL_ID)

    message = f"""
🚨 NUOVA RECLUTA IDENTIFICATA

BENVENUTO PALLA DI LARDO {member.mention}

Hai appena messo piede nel Discord degli ITA, Warden Loyalist (Server Able).

SE SEI UN SOLDATO ITALIANO:
vai immediatamente nel canale #presentazioni e fatti conoscere.
Altrimenti vai a ciucciarti il dito nei colonial!

SE SEI UN AMBASCIATORE DI UN ALTRO CLAN WARDEN:
procedi alla verifica nel canale #get-verified.

Adesso fila a fare il tuo dovere, recluta.


────────────────────


Welcome {member.mention}!

This Discord is dedicated to ITA Warden Loyalists on Able server.

If you are an Italian player, please introduce yourself in #presentazioni.

If you are an ambassador from another Warden clan, please proceed with verification in #get-verified.

Thank you and welcome to the server.
"""

    await channel.send(message)

bot.run(os.getenv("TOKEN"))
