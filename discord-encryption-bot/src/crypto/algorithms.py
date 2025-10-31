SYMMETRIC_ALGORITHMS = {
    "aes-gcm-256": {
        "display": "AES-GCM (256)",
        "auth": True,
        "notes": "AEAD; recommended default"
    },
    "chacha20poly1305": {
        "display": "ChaCha20-Poly1305",
        "auth": True,
        "notes": "AEAD; performant on mobile"
    },
    "aes-ctr-256": {
        "display": "AES-CTR (256)",
        "auth": False,
        "notes": "Stream mode — requires HMAC for authentication"
    }
}

ASYMMETRIC_ALGORITHMS = {
    "rsa-2048-oaep": {
        "display": "RSA 2048 OAEP",
        "usage": "encrypt/decrypt",
        "notes": "Common RSA encryption scheme"
    },
    "rsa-4096-oaep": {
        "display": "RSA 4096 OAEP",
        "usage": "encrypt/decrypt",
        "notes": "Higher security, slower"
    },
    "x25519": {
        "display": "X25519",
        "usage": "key-agreement",
        "notes": "Use for ECDH to derive symmetric keys"
    }
}

HYBRID_ALGORITHMS = {
    "hybrid-rsa-aes-gcm": {
        "display": "Hybrid RSA + AES-GCM",
        "components": ["rsa-2048-oaep", "aes-gcm-256"],
        "notes": "RSA wraps symmetric AES key; AES-GCM encrypts payload"
    },
    "hybrid-x25519-chacha": {
        "display": "Hybrid X25519 + ChaCha20-Poly1305",
        "components": ["x25519", "chacha20poly1305"],
        "notes": "X25519 ECDH derives key; ChaCha20-Poly1305 encrypts payload"
    }
}

ALL_ALGORITHMS = {
    **{k: {"type": "symmetric", **v} for k, v in SYMMETRIC_ALGORITHMS.items()},
    **{k: {"type": "asymmetric", **v} for k, v in ASYMMETRIC_ALGORITHMS.items()},
    **{k: {"type": "hybrid", **v} for k, v in HYBRID_ALGORITHMS.items()},
}

def is_valid_algorithm(label: str) -> bool:
    return label in ALL_ALGORITHMS

def algorithm_type(label: str) -> str:
    return ALL_ALGORITHMS.get(label, {}).get("type")