from typing import Callable, Dict, Any
from ..encrypt import register_encryptor

DECRYPTORS: Dict[str, Callable] = {}

def register_decryptor(name: str):
    def decorator(func: Callable):
        DECRYPTORS[name] = func
        return func
    return decorator

def get_decryptor(name: str) -> Callable:
    return DECRYPTORS.get(name)

@register_encryptor("algorithm-name")
def encrypt(recipient_key: bytes, data: bytes, **kwargs) -> Dict[str, Any]:
    """
    TODO: Implement hybrid encryption scheme
    Returns: dict with wrapped key, ciphertext and other needed values
    """
    raise NotImplementedError()