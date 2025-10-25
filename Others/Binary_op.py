def text_to_binary(text):
    binary_string = ""
    for i in text:
        ascii_value = ord(i)
        bin_value = format(ascii_value, "08b")
        binary_string += bin_value
    return binary_string

def binary_to_text(bincode):
    characters = []
    each = ""
    count = 0
    for i in bincode:
        if count < 8:
            each += i
            count = count + 1
        else:
            characters.append(each)
            each = i
            count = 1
    if each:
        characters.append(each)
    out = ""
    for i in characters:
        out = out + chr(int(i,2))
    return out

print("Enter 1 for text to binary code\nEnter 2 for binary to text mode")
choice = input("Enter a mode to operate: ")
if choice == "1":
    inp = input("Enter a message: ")
    print(text_to_binary(inp))
elif choice =="2":
    bin_code = input("Enter binary code: ")
    print(binary_to_text(bin_code))