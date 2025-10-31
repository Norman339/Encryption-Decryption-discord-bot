from typing import Dict, Any
from ..decrypt import register_decryptor

@register_decryptor("hybrid-rsa-aes-gcm")
def decrypt(private_key: bytes, **kwargs) -> bytes:
    """
    TODO: Implement RSA+AES-GCM hybrid decryption
    1. Decrypt wrapped AES key with RSA-OAEP
    2. Use AES key to decrypt data with AES-GCM
    Args:
        private_key: RSA private key
        **kwargs: must include 'wrapped_key', 'ciphertext', 'nonce', 'tag'
    Returns:
        decrypted plaintext bytes
    """
    raise NotImplementedError("Hybrid RSA+AES-GCM decryption not implemented")