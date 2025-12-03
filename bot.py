import discord
from discord.ext import commands
import requests
import re
import os

# --- LOAD ENVIRONMENT VARIABLES ---
SPREADSHEET_ID = os.environ.get("SPREADSHEET_ID")
API_KEY = os.environ.get("GOOGLE_API_KEY")
RANGE = os.environ.get("SHEET_RANGE")  # example: "'Form%20responses%201'!A2:I"

# --- DISCORD SETUP ---
intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)


# --- CLEAN DISCORD USERNAMES ---
def clean_discord_name(name):
    """Remove @ prefix and #discriminator suffix."""
    if name is None:
        return ""
    name = name.strip()
    name = re.sub(r'^@', '', name)
    name = re.sub(r'#\d{4}$', '', name)
    return name.lower()


# --- FETCH VERIFIED USERS FROM GOOGLE SHEETS ---
def get_verified_users():
    url = f"https://sheets.googleapis.com/v4/spreadsheets/{SPREADSHEET_ID}/values/{RANGE}?key={API_KEY}"
    response = requests.get(url)
    data = response.json()

    try:
        rows = data["values"]
        verified_users = {}

        for row in rows[1:]:  # skip header
            if len(row) >= 8:
                student_id = row[3]
                discord_username = clean_discord_name(row[7])
                discord_id = row[7]

                verified_users[student_id] = {
                    "username": discord_username,
                    "discord_id": discord_id
                }
        return verified_users

    except KeyError:
        print("ERROR: Failed to read Google Sheet data.")
        return {}


# --- BOT EVENTS ---
@bot.event
async def on_ready():
    print(f"Logged in as {bot.user.name}")


@bot.command()
async def mytag(ctx):
    await ctx.send(f"Your Discord username is: {ctx.author}")
    print(f"User {ctx.author} ran !mytag")


@bot.command()
async def verify(ctx, student_id):
    user_id = str(ctx.author.id)
    user_tag = str(ctx.author)
    clean_tag = clean_discord_name(user_tag)
    guild = ctx.guild

    print(f"LOG: Verify command by user_id: {user_id}, user_tag: {user_tag}, student_id: {student_id}")

    verified_users = get_verified_users()

    if student_id not in verified_users:
        await ctx.send("❌ Verification failed. Student ID not found. Please contact an admin.")
        return

    expected = verified_users[student_id]
    print(f"SUCCESS: Student ID found. Expected username: {expected['username']}, Expected ID: {expected['discord_id']}")

    # check ID or name match
    if expected["discord_id"] == user_id or expected["username"] == clean_tag:
        members_role = discord.utils.get(guild.roles, name="Member")
        waiting_role = discord.utils.get(guild.roles, name="Waiting")

        if not members_role or not waiting_role:
            await ctx.send("⚠️ Missing roles 'Member' or 'Waiting'. Contact admin.")
            return

        await ctx.author.add_roles(members_role)
        await ctx.author.remove_roles(waiting_role)

        try:
            await ctx.author.send(
                "Hello and welcome to SGDC! ✅ Your verification is successful.\n"
                "You now have access to all channels.\n\n"
                "Please do not reply to me, I am only a bot."
            )
        except:
            pass

        await ctx.message.add_reaction("✅")
        await ctx.message.add_reaction("👋")

    else:
        await ctx.send("❌ Verification failed. Username or ID does not match our records.")
        await ctx.message.add_reaction("❌")


# --- RUN BOT ---
bot.run(os.environ.get("DISCORD_TOKEN"))
