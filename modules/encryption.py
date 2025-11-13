import secrets
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

# Symmetric Encryption using AES
def aes_encrypt_decrypt(message):
    key = secrets.token_bytes(32)  # AES-256 key
    nonce = secrets.token_bytes(12)  # AES GCM nonce
    aes_object = AESGCM(key)

    ciphertext = nonce + aes_object.encrypt(nonce, message, None)
    plaintext = aes_object.decrypt(ciphertext[:12], ciphertext[12:], None)

    return key.hex(), ciphertext.hex(), plaintext.decode()

# Asymmetric Encryption using RSA
def rsa_encrypt_decrypt(message):
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    public_key = private_key.public_key()

    cipher_text = public_key.encrypt()


if __name__ == "__main__":
    message = b"This is a miawesome message!"
    key, ciphertext, plaintext = aes_encrypt_decrypt(message)
    print(f"AES Key: {key}")
    print(f"Ciphertext: {ciphertext}")
    print(f"Decrypted Plaintext: {plaintext}")