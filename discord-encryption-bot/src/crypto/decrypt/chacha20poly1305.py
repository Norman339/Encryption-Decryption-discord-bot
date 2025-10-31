from typing import Dict, Any
from ..decrypt import register_decryptor

@register_decryptor("chacha20poly1305")
def decrypt(key: bytes, **kwargs) -> bytes:
    """
    TODO: Implement ChaCha20-Poly1305 decryption
    Args:
        key: 32 bytes key
        **kwargs: must include 'ciphertext', 'nonce', 'tag'
    Returns:
        decrypted plaintext bytes
    """
    raise NotImplementedError("ChaCha20-Poly1305 decryption not implemented")