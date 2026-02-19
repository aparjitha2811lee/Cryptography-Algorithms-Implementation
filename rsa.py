from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

# Generate RSA key pair
key = RSA.generate(2048)
public_key = key.publickey()

# Encrypt
cipher = PKCS1_OAEP.new(public_key)
message = b"Secure Message"
encrypted_message = cipher.encrypt(message)

print("Encrypted:", encrypted_message)

# Decrypt
cipher_dec = PKCS1_OAEP.new(key)
decrypted_message = cipher_dec.decrypt(encrypted_message)

print("Decrypted:", decrypted_message.decode())
