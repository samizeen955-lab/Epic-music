import discord
from discord.ui import View, Button
import yt_dlp
import asyncio

ytdlp_opts = {
    'format': 'bestaudio',
    'quiet': True,
}

ffmpeg_opts = {
    'before_options': '-reconnect 1 -reconnect_streamed 1',
    'options': '-vn'
}

class MusicView(View):
    def __init__(self, vc):
        super().__init__(timeout=None)
        self.vc = vc

    @discord.ui.button(label="⏸ Pause", style=discord.ButtonStyle.gray)
    async def pause(self, interaction, button):
        self.vc.pause()
        await interaction.response.defer()

    @discord.ui.button(label="▶ Resume", style=discord.ButtonStyle.green)
    async def resume(self, interaction, button):
        self.vc.resume()
        await interaction.response.defer()

    @discord.ui.button(label="⏭ Next", style=discord.ButtonStyle.blurple)
    async def next(self, interaction, button):
        self.vc.stop()
        await interaction.response.defer()

    @discord.ui.button(label="⏹ Disconnect", style=discord.ButtonStyle.red)
    async def stop(self, interaction, button):
        await self.vc.disconnect()
        await interaction.response.defer()

async def play_music(ctx, url):
    vc = ctx.voice_client
    with yt_dlp.YoutubeDL(ytdlp_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        audio = info['url']

    vc.play(discord.FFmpegPCMAudio(audio, **ffmpeg_opts))
