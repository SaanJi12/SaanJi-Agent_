import os
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import (
    Encoding, PrivateFormat, PublicFormat, NoEncryption)

os.makedirs("keys", exist_ok=True)
pk  = Ed25519PrivateKey.generate()
pub = pk.public_key()

with open("keys/private.key","wb") as f:
    f.write(pk.private_bytes(Encoding.Raw, PrivateFormat.Raw, NoEncryption()))
with open("keys/public.key","wb") as f:
    f.write(pub.public_bytes(Encoding.Raw, PublicFormat.Raw))

print("Keypair OK!")
print("Public key:", pub.public_bytes(Encoding.Raw, PublicFormat.Raw).hex())
