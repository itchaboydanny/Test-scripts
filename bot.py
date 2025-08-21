import discord
from discord.ext import commands
import json

with open("config.json") as f:
    config = json.load(f)

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot connected as {bot.user}")

@bot.command(name="announce")
async def announce(ctx, version: str, *, content: str):
    author_role_ids = [role.id for role in ctx.author.roles]
    if not any(role_id in config["allowed_role_ids"] for role_id in author_role_ids):
        return await ctx.send("❌ You don't have permission to use this command.")

    if ctx.channel.id != config["channel_id"]:
        return await ctx.send("❌ You can't use this command in this channel.")

    try:
        description, links = content.split("[Links]")
    except ValueError:
        return await ctx.send("⚠️ Incorrect format. Use:\n`!announce \"Version\" \"Changelog [Links] Links here`")

    embed = discord.Embed(
        title="🔔 Update Announcement",
        description=f"**{version} is now live!**",
        color=0x00ffcc
    )
    embed.add_field(name="🛠 Changelog", value=description.strip(), inline=False)
    embed.add_field(name="🔗 Links", value=links.strip(), inline=False)
    embed.set_footer(text=f"Posted by {ctx.author.display_name}")
    embed.timestamp = discord.utils.utcnow()

    await ctx.send(embed=embed)

bot.run(config["token"])
