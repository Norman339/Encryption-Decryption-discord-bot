from discord.ext import commands
from crypto.encrypt import get_encryptor
from crypto.algorithms import is_valid_algorithm, algorithm_type

class EncryptionCommands(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.command(name="encrypt")
    async def encrypt_cmd(self, ctx: commands.Context, algorithm: str, *, data: str):
        """
        Usage:
          !encrypt <algorithm> <plaintext>
        Example:
          !encrypt aes-gcm-256 "hello world"
        """
        if not is_valid_algorithm(algorithm):
            await ctx.send(f"Unknown algorithm: {algorithm}")
            return

        try:
            # Get the encryptor function for this algorithm
            encryptor = get_encryptor(algorithm)
            if not encryptor:
                await ctx.send(f"Encryption not implemented for: {algorithm}")
                return

            # Placeholder: use fake key for now
            fake_key = b"placeholder" * 4
            
            # Call the encryptor (will raise NotImplementedError until implemented)
            result = encryptor(fake_key, data.encode())
            
            # Format result nicely
            output = f"Encrypted with {algorithm}:\n"
            for k, v in result.items():
                output += f"{k}: {v}\n"
            
            await ctx.send(output)

        except NotImplementedError:
            await ctx.send(f"Encryption not implemented yet for: {algorithm}")
        except Exception as e:
            await ctx.send(f"Encryption failed: {str(e)}")

def setup(bot: commands.Bot):
    bot.add_cog(EncryptionCommands(bot))