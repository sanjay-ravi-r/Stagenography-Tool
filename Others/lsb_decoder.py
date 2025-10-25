from PIL import Image

def decode_image(img_path):
    img = Image.open(img_path)
    pixels = img.load()

    binary_message = ""
    decoded_message = ""

    for y in range(img.height):
        for x in range(img.width):
            pixel = list(pixels[x,y])
            for channel in pixel:
                bit = channel & 1
                binary_message += str(bit)

                if len(binary_message)%8 == 0:
                    byte = binary_message[-8:]
                    char = chr(int(byte,2))
                    decoded_message += char

                    if decoded_message.endswith("$$END$$"):
                        return decoded_message[:-7]
    return decoded_message


hidden_text = decode_image("Encoded.png")
print(hidden_text)