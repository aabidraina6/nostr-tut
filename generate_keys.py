import secrets
from ecdsa import SigningKey, SECP256k1
from pynostr.key import PrivateKey

raw_secret = secrets.token_bytes(32)
private_key_hex = raw_secret.hex()

sk = SigningKey.from_string(raw_secret, curve= SECP256k1)
vk = sk.verifying_key

public_key_hex = vk.to_string("compressed")[-32:].hex()

#convert to human readable (nsec/npub)

identity = PrivateKey(raw_secret)
nsec = identity.bech32()
npub = identity.public_key.bech32()

print(f"HEX PRIVATE: {private_key_hex}")
print(f"USER PRIVATE (nsec): {nsec}\n")
print(f"HEX PUBLIC:  {public_key_hex}")
print(f"USER PUBLIC (npub):  {npub}")