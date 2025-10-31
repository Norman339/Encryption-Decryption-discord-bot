from typing import Dict, Any
from ..decrypt import register_decryptor

@register_decryptor("x25519")
def decrypt(private_key: bytes, **kwargs) -> bytes:
    """
    TODO: Implement X25519 decryption
    Args:
        private_key: X25519 private key
        **kwargs: must include 'ephemeral_public', 'ciphertext'
    Returns:
        decrypted plaintext bytes
    """
    raise NotImplementedError("X25519 decryption not implemented")