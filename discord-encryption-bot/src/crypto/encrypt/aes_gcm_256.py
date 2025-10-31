from typing import Dict, Any
from ..encrypt import register_encryptor

@register_encryptor("aes-gcm-256")
def encrypt(key: bytes, data: bytes, **kwargs) -> Dict[str, Any]:
    """
    TODO: Implement AES-GCM-256 encryption
    Args:
        key: 32 bytes key
        data: plaintext bytes
        **kwargs: optional aad (associated data)
    Returns:
        dict with 'ciphertext', 'nonce', and 'tag'
    """
    raise NotImplementedError("AES-GCM-256 encryption not implemented")