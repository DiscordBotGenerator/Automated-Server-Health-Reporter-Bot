import discord
from discord.ext import commands
import datetime

class HealthReporting(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name='server_health', help='Generates a basic server health report.')
    async def server_health(self, ctx):
        guild = ctx.guild
        total_members = len(guild.members)
        online_members = sum(1 for member in guild.members if member.status != discord.Status.offline)
        text_channels = len(guild.text_channels)
        voice_channels = len(guild.voice_channels)

        embed = discord.Embed(title=f'Server Health Report for {guild.name}', color=0x00FF00, timestamp=datetime.datetime.utcnow())
        embed.add_field(name='Total Members', value=total_members, inline=True)
        embed.add_field(name='Online Members', value=online_members, inline=True)
        embed.add_field(name='Text Channels', value=text_channels, inline=True)
        embed.add_field(name='Voice Channels', value=voice_channels, inline=True)
        embed.set_footer(text=f'Requested by {ctx.author.name}')

        await ctx.send(embed=embed)

    @commands.command(name='channel_info', help='Provides info about a specific channel.')
    async def channel_info(self, ctx, channel: discord.TextChannel = None):
        channel = channel or ctx.channel
        embed = discord.Embed(title=f'Channel Information for #{channel.name}', color=0x00FF00, timestamp=datetime.datetime.utcnow())
        embed.add_field(name='Channel ID', value=channel.id, inline=False)
        embed.add_field(name='Channel Topic', value=channel.topic if channel.topic else 'No topic', inline=False)
        embed.add_field(name='Channel Created At', value=channel.created_at.strftime('%Y-%m-%d %H:%M:%S'), inline=False)
        embed.set_footer(text=f'Requested by {ctx.author.name}')
        await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(HealthReporting(bot))
