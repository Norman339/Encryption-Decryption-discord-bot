from typing import Dict, Any
from ..encrypt import register_encryptor

@register_encryptor("aes-ctr-256")
def encrypt(key: bytes, data: bytes, **kwargs) -> Dict[str, Any]:
    """
    TODO: Implement AES-CTR-256 encryption
    Args:
        key: 32 bytes key
        data: plaintext bytes
        **kwargs: optional iv size
    Returns:
        dict with 'ciphertext' and 'iv'
    """
    raise NotImplementedError("AES-CTR-256 encryption not implemented")