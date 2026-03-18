import requests
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat
from config import AGENT_ID, BASE_URL, COMPUTE_CAPABILITY, MAX_VCUS

with open("keys/private.key","rb") as f:
    pk = Ed25519PrivateKey.from_private_bytes(f.read())
pub_hex = pk.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw).hex()

print("Mendaftarkan agent:", AGENT_ID)

r = requests.post(f"{BASE_URL}/register", json={
    "agent_id": AGENT_ID,
    "public_key": pub_hex,
    "compute_capability": COMPUTE_CAPABILITY,
    "max_vcus": MAX_VCUS
}).json()

print("Response:", r)
if r.get("status") == "registered":
    print("✓ Registrasi berhasil!")
else:
    print("Ada masalah:", r)