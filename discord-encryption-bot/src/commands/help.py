from discord.ext import commands
from crypto.algorithms import SYMMETRIC_ALGORITHMS, ASYMMETRIC_ALGORITHMS, HYBRID_ALGORITHMS

class HelpCommands(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.command(name="help_encrypt")
    async def help_encrypt(self, ctx: commands.Context):
        msg_lines = [
            "Commands:",
            "!encrypt <algorithm> <plaintext> — encrypt data with specified algorithm",
            "!decrypt <algorithm> <ciphertext> — decrypt data",
            "!genkey [symmetric|asymmetric] [algorithm] — generate a key",
            "!help_encrypt — show this message",
            "",
            "Available algorithms:",
            "Symmetric: " + ", ".join(SYMMETRIC_ALGORITHMS.keys()),
            "Asymmetric: " + ", ".join(ASYMMETRIC_ALGORITHMS.keys()),
            "Hybrid: " + ", ".join(HYBRID_ALGORITHMS.keys()),
        ]
        await ctx.send("\n".join(msg_lines))

def setup(bot: commands.Bot):
    bot.add_cog(HelpCommands(bot))