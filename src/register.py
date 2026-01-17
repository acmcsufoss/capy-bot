import os
import asyncio
import httpx
from dotenv import load_dotenv
from commands import test_command

load_dotenv()

token = os.getenv("DISCORD_TOKEN")
application_id = os.getenv("DISCORD_APPLICATION_ID")

if not token:
    raise Exception("DISCORD_TOKEN not set.")

if not application_id:
    raise Exception("DISCORD_APPLICATION_ID not set.")


async def register_global_commands():
    url = f"https://discord.com/api/v10/applications/{application_id}/commands"
    await register_commands(url)


async def register_commands(url):
    async with httpx.AsyncClient() as client:
        response = await client.put(
            url,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bot {token}",
            },
            json=[test_command],
        )

    if response.is_success:
        print("Registered all commands")
    else:
        print(f"Error registering commands: {response.status_code}")
        print(response.text)

    return response


if __name__ == "__main__":
    asyncio.run(register_global_commands())
