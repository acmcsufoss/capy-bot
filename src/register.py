import os
import httpx
from .commands import test_command

token = os.getenv("DISCORD_TOKEN")
application_id = os.getenv("APPLICATION_ID")

if not token:
    raise Exception("DISCORD_TOKEN not set.")

if not application_id:
    raise Exception("APPLICATTION_ID not set.")

async def register_global_commands():
    url = f"https://discord.com/api/v10/applications/{application_id}/commands"
    await register_commands(url)

async def register_commands(url):
    with httpx.AsyncClient() as client:
        response = await client.get(url)
