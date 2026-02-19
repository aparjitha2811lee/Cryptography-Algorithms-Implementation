import hashlib

message = "mypassword123"

hash_object = hashlib.sha256(message.encode())
hash_value = hash_object.hexdigest()

print("Original Message:", message)
print("SHA256 Hash:", hash_value)

