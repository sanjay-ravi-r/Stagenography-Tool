from PIL import Image

def text_to_binary(text):
    binary_string = ""
    for i in text:
        ascii_value = ord(i)
        bin_value = format(ascii_value, "08b")
        binary_string += bin_value
    return binary_string

img = Image.open("Gemini.png")
pixels = img.load()

inp = input("Enter message to be encoded: ")


binary_message = text_to_binary(inp+"$$END$$")
index = 0

for y in range(img.height):
    for x in range(img.width):
        pixel = list(pixels[x,y])
        for channel in range(len(pixel)):
            if index < len(binary_message):
                bit = int(binary_message[index])
                pixel[channel] = (pixel[channel] & ~1) | bit
                index += 1
            pixels[x,y] = tuple(pixel)
img.save("Encoded.png")