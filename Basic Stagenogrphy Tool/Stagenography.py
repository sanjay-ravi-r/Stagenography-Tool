from PIL import Image

def text_to_binary(message):
    message += "$$END$$"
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
        encode_image(message)
    
    pixels = img.load()
    encode = text_to_binary(message)

    if len(encode) > (img.width * img.height * 3):
        print("\nThe message is too long, so encoding this is not possible, try making it into parts and try again")
        encode_image(message)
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
        img = Image.open(img_path)
        pixels = img.load()
    except:
        print("\nCheck the image path and try again")
        path = input("Enter correct path: ")
        decode_image(path)
    
    decoded_bin = ""
    actual_message = ""

    for y in range(img.height):
        for x in range(img.width):
            pixel = pixels[x,y]
            for channel in pixel:
                bit = channel & 1
                decoded_bin += str(bit)

                if len(decoded_bin)%8 == 0:
                    byte = decoded_bin[-8:]
                    char = chr(int(byte,2))
                    actual_message += char

                    if actual_message.endswith("$$END$$"):
                        actual_message = actual_message[:-7]
                        print(f"The decoded message from the given image is:\n{actual_message}")
                        return 
    print(f"The decoded message from the given image is:\n{actual_message}")
    return     
                    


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
        continue