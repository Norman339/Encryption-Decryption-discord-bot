from discord.ext import commands
from cryptography.hazmat.primitives.asymmetric import rsa, x25519
from cryptography.hazmat.primitives import serialization
import os
from storage.database import Database

class KeyManagementCommands(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        db_path = os.path.join(os.path.dirname(__file__), "..", "..", "data", "bot_storage.db")
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.db = Database(db_path)

    @commands.command(name="genkey")
    async def genkey(self, ctx: commands.Context, typ: str = "symmetric", algorithm: str = None):
        typ = typ.lower()
        algorithm = algorithm or ("aes-gcm-256" if typ == "symmetric" else "rsa-2048-oaep")

        if typ == "symmetric":
            # AES-256 key
            key = os.urandom(32)
            self.db.store_key(ctx.author.id, "key-symmetric", algorithm, key, {"created_by": str(ctx.author)})
            try:
                await ctx.author.send(f"Symmetric key generated for {algorithm}. It is stored for your account.")
            except Exception:
                await ctx.send("Key generated but I couldn't DM you; check your privacy settings.")
                return
            await ctx.send("Symmetric key generated and sent to your DMs (private).")

        elif typ == "asymmetric":
            if algorithm.startswith("rsa"):
                # RSA keypair
                size = 4096 if "4096" in algorithm else 2048
                priv = rsa.generate_private_key(public_exponent=65537, key_size=size)
                priv_bytes = priv.private_bytes(
                    encoding=serialization.Encoding.PEM,
                    format=serialization.PrivateFormat.PKCS8,
                    encryption_algorithm=serialization.NoEncryption()
                )
                pub_bytes = priv.public_key().public_bytes(
                    encoding=serialization.Encoding.PEM,
                    format=serialization.PublicFormat.SubjectPublicKeyInfo
                )
                # store private and public
                self.db.store_key(ctx.author.id, "key-private", algorithm, priv_bytes, {"created_by": str(ctx.author)})
                self.db.store_key(ctx.author.id, "key-public", algorithm, pub_bytes, {"created_by": str(ctx.author)})
                try:
                    await ctx.author.send("RSA keypair generated. Private key stored securely; public key attached.", file=None)
                    await ctx.author.send(f"Public key:\n```{pub_bytes.decode()}```")
                except Exception:
                    await ctx.send("Keypair generated but could not DM you. Private key stored.")
                    return
                await ctx.send("Asymmetric RSA keypair generated and stored (private key kept secret).")

            elif algorithm == "x25519":
                priv = x25519.X25519PrivateKey.generate()
                priv_bytes = priv.private_bytes(
                    encoding=serialization.Encoding.PEM,
                    format=serialization.PrivateFormat.PKCS8,
                    encryption_algorithm=serialization.NoEncryption()
                )
                pub_bytes = priv.public_key().public_bytes(
                    encoding=serialization.Encoding.Raw,
                    format=serialization.PublicFormat.Raw
                )
                self.db.store_key(ctx.author.id, "key-private", algorithm, priv_bytes, {"created_by": str(ctx.author)})
                self.db.store_key(ctx.author.id, "key-public", algorithm, pub_bytes, {"created_by": str(ctx.author)})
                try:
                    await ctx.author.send("X25519 keypair generated. Private key stored securely.")
                    await ctx.author.send(f"Public key (base64): {pub_bytes.hex()}")
                except Exception:
                    await ctx.send("Keypair generated but could not DM you. Private key stored.")
                    return
                await ctx.send("X25519 keypair generated and stored (private key kept secret).")

            else:
                await ctx.send(f"Unsupported asymmetric algorithm: {algorithm}")
        else:
            await ctx.send("Invalid type. Use 'symmetric' or 'asymmetric'.")

def setup(bot: commands.Bot):
    bot.add_cog(KeyManagementCommands(bot))