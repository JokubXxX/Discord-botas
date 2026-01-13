import discord
import random
import asyncio
token = "TAVO-TOKEN"

leidimai = discord.Intents.default()
leidimai.message_content = True
leidimai.members = True

client = discord.Client(intents=leidimai)

jokes = [
    "Who said, that's easy to programe, when we have ERRORS??",
    "How does your pc talk? With bites?",
    "Someone asked me, do I like chesse? How does chesse even taste like?",
    "How did you broked your bone? HOW? If I would brake something, I would be off, I think..."
    ]
@client.event
async def on_ready():
    print(f"Joined as {client.user}")

@client.event
async def on_message(message):
    #!help
    if message.content.startswith("!help"):
        await message.channel.send(f"{client.user}'s commands:\n!roll - rolls dice (from 1 to 6)\n!flip - flips coin\n!timer <sec> - starts timer for some seconds\n!bomb - starts random timer\n!jokes - random jokes\n!roles - shows every role and people who have that role\n!poll <question> - creates a poll\n\nADMINISTRATOR ONLY:\n!clear - clears chat history\n!shutdown - turns off bot")
    #!roll isridena kauliuka
    elif message.content.startswith("!roll"):
        kauliukas = random.randint(1, 6)
        await message.channel.send(f"Dice rolled: {kauliukas}")
    #!flip meta moneta
    elif message.content.startswith("!flip"):
        moneta = random.randint(1, 2)
        if moneta == 1:
            await message.channel.send("Coin landed on TAILS!") #herbas
        else:
            await message.channel.send("Coin landed on HEADS!") #skaicius
    #!timer pradeda sekundziu laikmati
    elif message.content.startswith("!timer"):
        parts = message.content.split()
        if len(parts) != 2:
            await message.channel.send("Please use: !timer <seconds>")
            return

        try:
            seconds = int(parts[1])
            await message.channel.send(f"Timer started for {seconds} seconds!")
            
            await asyncio.sleep(seconds)
            
            await message.channel.send(f"Timer ({seconds} seconds) ended!")
        
        except ValueError:
            await message.channel.send("Enter only the number of seconds")
    #!bomb random timeris
    elif message.content.startswith("!bomb"):
        seconds = random.randint(1, 30)

        await message.channel.send(f"Bomb is about to explode!")

        await asyncio.sleep(seconds)

        await message.channel.send("BOOM! Bomb exploded!")
    #!joke
    elif message.content.startswith("!joke"):
        await message.channel.send(random.choice(jokes))
    #!roles isrikiuoja roles ir kokie zmones jas turi
    elif message.content.startswith("!roles"):
        roles_info = ""
        for role in message.guild.roles:
            if role.is_default():  # išjungia @everyone
                continue
            members = [member.name for member in role.members]
            roles_info += f"**{role.name}**: {', '.join(members) if members else 'No members'}\n"
        await message.channel.send(roles_info or "No roles found.")
    #!poll <klausimas> sukuria poll
    elif message.content.startswith("!poll"):
        parts = message.content.split(maxsplit=1)
        if len(parts) < 2:
            await message.channel.send("Please use: `!poll <question>`")
            return
        question = parts[1]
        embed = discord.Embed(title="Poll", description=question, color=0x00ff00)
        poll_message = await message.channel.send(embed=embed)
        await poll_message.add_reaction("✅")
        await poll_message.add_reaction("❌")
    #!shutdown isjungia bota
    elif message.content.startswith("!shutdown"):
        if message.author.guild_permissions.administrator:
            embed = discord.Embed(
                title="Bot Shutdown",
                description=f"Bot was shutdown by {message.author.mention}",
                color=0xff0000  # raudona spalva
        )
            await message.channel.send(embed=embed)
            await client.close()
        else:
            await message.channel.send("You need Administrator permission to use this command!")
    #!clear istrina chato senas zinutes
    elif message.content.startswith("!clear"):
        if message.author.guild_permissions.administrator:
            deleted = await message.channel.purge()
            await message.channel.send(f"{len(deleted)} messages deleted!", delete_after=5)
        else:
            await message.channel.send("You need Administrator permission to use this command!")




    

client.run(token)
