import discord
from discord.ext import commands
from music import play_music, MusicView
import asyncio
import os

TOKEN = os.getenv("TOKEN")

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged as {bot.user}")

@bot.command()
async def join(ctx):
    if ctx.author.voice:
        await ctx.author.voice.channel.connect()
        await ctx.send("🎧 Joined voice channel")

@bot.command()
async def play(ctx, *, url):
    vc = ctx.voice_client
    if not vc:
        await ctx.author.voice.channel.connect()
        vc = ctx.voice_client

    embed = discord.Embed(
        title="🎵 Now Playing",
        description="Music in progress",
        color=0x00ffcc
    )
    embed.set_image(url="https://media1.giphy.com/media/v1.Y2lkPTc5MGI3NjExZnRiNGpzcXcza3pyNzF1cnJ0dTgxcGR5ZmM3NnRhZmR1bGI5YWJmZyZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/l4KhU4Foe4yMMYJzO/giphy.gif")

    view = MusicView(vc)
    await ctx.send(embed=embed, view=view)

    await play_music(ctx, url)

@bot.event
async def on_voice_state_update(member, before, after):
    vc = member.guild.voice_client
    if vc and len(vc.channel.members) == 1:
        await asyncio.sleep(60)
        if len(vc.channel.members) == 1:
            await vc.disconnect()

bot.run(TOKEN)
