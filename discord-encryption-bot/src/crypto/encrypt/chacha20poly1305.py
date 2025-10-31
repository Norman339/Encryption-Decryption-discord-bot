from typing import Dict, Any
from ..encrypt import register_encryptor

@register_encryptor("chacha20poly1305")
def encrypt(key: bytes, data: bytes, **kwargs) -> Dict[str, Any]:
    """
    TODO: Implement ChaCha20-Poly1305 encryption
    Args:
        key: 32 bytes key
        data: plaintext bytes
        **kwargs: optional aad
    Returns:
        dict with 'ciphertext', 'nonce', and 'tag'
    """
    raise NotImplementedError("ChaCha20-Poly1305 encryption not implemented")