from typing import Callable, Dict

ENCRYPTORS: Dict[str, Callable] = {}

def register_encryptor(name: str):
    def decorator(func: Callable):
        ENCRYPTORS[name] = func
        return func
    return decorator

def get_encryptor(name: str) -> Callable:
    return ENCRYPTORS.get(name)