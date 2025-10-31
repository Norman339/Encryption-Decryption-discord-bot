import os
import sys

# ensure the package root (src) is on sys.path so "commands.*" imports resolve
_src_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if _src_dir not in sys.path:
    sys.path.insert(0, _src_dir)

import discord
from discord.ext import commands

class EncryptionBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True  # enable if you turned it on in the Developer Portal
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        # Import all command cogs
        from commands.encryption import EncryptionCommands
        from commands.decryption import DecryptionCommands
        from commands.key_management import KeyManagementCommands
        from commands.help import HelpCommands

        await self.add_cog(EncryptionCommands(self))
        await self.add_cog(DecryptionCommands(self))
        await self.add_cog(KeyManagementCommands(self))
        await self.add_cog(HelpCommands(self))

if __name__ == "__main__":
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        print("DISCORD_TOKEN environment variable not set")
        raise SystemExit(1)
    print("Starting bot...")
    bot = EncryptionBot()
    bot.run(token)