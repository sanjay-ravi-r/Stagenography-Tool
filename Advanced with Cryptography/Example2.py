from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
import base64

'''
KDF = Key Derivation Function
It takes:
    a password
    a random “salt”
        and produces a fixed-length, strong key

The most common KDF is PBKDF2HMAC
'''

password = b"mypassword123"
salt = b"12345678"

kdf = PBKDF2HMAC(
    algorithm = hashes.SHA256(),
    length = 32,
    salt = salt,
    iterations = 100000,
    backend = default_backend()
)

key = base64.urlsafe_b64encode(kdf.derive(password))
print("Derived Key: ",key)