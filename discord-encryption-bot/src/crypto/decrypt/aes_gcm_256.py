from typing import Dict, Any
from ..decrypt import register_decryptor

@register_decryptor("aes-gcm-256")
def decrypt(key: bytes, **kwargs) -> bytes:
    """
    TODO: Implement AES-GCM-256 decryption
    Args:
        key: 32 bytes key
        **kwargs: must include 'ciphertext', 'nonce', 'tag'
    Returns:
        decrypted plaintext bytes
    """
    raise NotImplementedError("AES-GCM-256 decryption not implemented")