from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
from cryptography.fernet import Fernet
import base64
from PIL import Image

salt = b"12345678"

def text_to_binary(message):
    binary_string = ""
    for i in message:
        binary_value = format(ord(i),"08b")
        binary_string += binary_value
    return binary_string     

def encode_image(message):
    img_src = input("Enter image location: ")

    try:
        img = Image.open(img_src)
    except:
        print("Enter a valid source image location\n")
        return
    
    pixels = img.load()

    password = input("Enter a password to encrypt: ").encode()
    

    kdf = PBKDF2HMAC(
        algorithm = hashes.SHA256(),
        length = 32,
        salt = salt,
        iterations = 100000,
        backend = default_backend()
    )
    key = base64.urlsafe_b64encode(kdf.derive(password))
    f = Fernet(key)
    encrypted = f.encrypt(message.encode())

    encode = text_to_binary(encrypted.decode()+"$$END$$")

    if len(encode) > (img.width * img.height * 3):
        print("\nThe message is too long, so encoding this is not possible, try making it into parts and try again")
        return
    else:
        index = 0
        for y in range(img.height):
            for x in range(img.width):
                pixel = list(pixels[x,y])
                for channel in range(len(pixel)):
                    if index < len(encode):
                        bit = int(encode[index])
                        pixel[channel] = (pixel[channel] & ~1) | bit
                        index += 1
                pixels[x,y] = tuple(pixel)
        img.save("Encoded_Image.png")
        print("\nThe message is encoded in the image successfully")
        return


def decode_image(img_path):
    try:
        password = input("Enter Password to decode: ").encode()
        img = Image.open(img_path)
        pixels = img.load()
    except:
        print("\nCheck the image path and try again")
        return
    
    decoded_bin = ""
    encrypted_message = ""

    for y in range(img.height):
        for x in range(img.width):
            pixel = pixels[x,y]
            for channel in pixel:
                bit = channel & 1
                decoded_bin += str(bit)

                if len(decoded_bin)%8 == 0:
                    byte = decoded_bin[-8:]
                    char = chr(int(byte,2))
                    encrypted_message += char

                    if encrypted_message.endswith("$$END$$"):
                        encrypted_message = encrypted_message[:-7]
    
                        encrypted_message = encrypted_message.encode()    
                        kdf = PBKDF2HMAC(
                            algorithm = hashes.SHA256(),
                            length = 32,
                            salt = salt,
                            iterations = 100000,
                            backend = default_backend()
                        )
                        key = base64.urlsafe_b64encode(kdf.derive(password))
                        f = Fernet(key)
                        try:
                            decrypted = f.decrypt(encrypted_message).decode()
                            print(f"The encoded message in the target image is: \n{decrypted}")
                        except:
                            print("\n Incorrect password or corrupted data.")
                        return
    print("\nNo hidded message found.")

print("Enter 1 for encoding a message in your image\nEnter 2 for decoding a message in your image\nEnter 3 to exit")

while True:
    choice = input("Enter the operation: ")
    if choice == "1":
        message = input("Enter message to be encoded:\n")
        encode_image(message)
    elif choice == "2":
        source = input("Enter source image location: ")
        decode_image(source)
    elif choice == "3":
        print("Hope this tool helped you, Thank you")
        break
    else:
        print("Invalid choice. Try choosing the available ones.")
        continue