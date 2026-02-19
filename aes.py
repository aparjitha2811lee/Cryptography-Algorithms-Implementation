from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

# Generate AES key
key = get_random_bytes(16)

# Create cipher object
cipher = AES.new(key, AES.MODE_EAX)

data = b"Hello Cybersecurity"

# Encrypt
ciphertext, tag = cipher.encrypt_and_digest(data)

print("Encrypted Data:", ciphertext)

# Decrypt
cipher_dec = AES.new(key, AES.MODE_EAX, cipher.nonce)
plaintext = cipher_dec.decrypt(ciphertext)

print("Decrypted Data:", plaintext.decode())
