from discord.ext import commands
from crypto.algorithms import is_valid_algorithm, algorithm_type

class DecryptionCommands(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.command(name="decrypt")
    async def decrypt_cmd(self, ctx: commands.Context, algorithm: str, *, data: str):
        """
        Usage:
          !decrypt <algorithm> <ciphertext_base64_or_raw>
        Example:
          !decrypt aes-gcm-256 SGVsbG8s...
        """
        if not is_valid_algorithm(algorithm):
            await ctx.send(f"Unknown algorithm: {algorithm}")
            return

        # only show placeholder behavior
        alg_type = algorithm_type(algorithm)
        await ctx.send(f"Decrypt placeholder: algorithm={algorithm} (type={alg_type}), received {len(data)} characters")

# allow programmatic cog loading if needed
def setup(bot: commands.Bot):
    bot.add_cog(DecryptionCommands(bot))