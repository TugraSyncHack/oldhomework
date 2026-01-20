import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

client = commands.Bot(command_prefix="!", intents=intents)

@client.event
async def on_ready():
    print(f'{client.user.name} hazır!')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if "https://" in message.content.lower():
        try:
            await message.author.ban(reason="Otomatik link engelleme")
            await message.channel.send(f"🚫 {message.author.mention} banlandı!")
            await message.delete()
        except Exception as e:
            print(f"Hata: {e}")

    await client.process_commands(message)

@client.command()
async def merhaba(ctx):
    await ctx.send("Merhaba!")

client.run('BURAYA_BOT_TOKENINI_YAZ')
