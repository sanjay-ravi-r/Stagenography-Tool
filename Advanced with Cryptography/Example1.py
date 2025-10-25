#Import fernet library from the cryptography library
from cryptography.fernet import Fernet

#Generate a key
key = Fernet.generate_key()
print(f"Key: {key}")

f = Fernet(key)

message = "Hello from Steganography"

encrypted = f.encrypt(message.encode())
print(f"Encrypted message: {encrypted}")

decrypted = f.decrypt(encrypted).decode()
print(f"Decrypted message: {decrypted}")