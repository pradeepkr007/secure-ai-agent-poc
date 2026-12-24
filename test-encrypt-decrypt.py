from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from encryption import encrypt_document, decrypt_document

dek = AESGCM.generate_key(bit_length=256)
document = b"Confidential project information"

encrypted = encrypt_document(
    document,
    dek,
    "project-codex-1",
    1,
)

#encrypted["ciphertext"] = (
#    encrypted["ciphertext"][:-1]
#    + bytes([encrypted["ciphertext"][-1] ^ 1])
#)

decrypted = decrypt_document(encrypted, dek)
assert decrypted == document
print("Encryption and decryption successful.")