from PIL import Image
img = Image.open("Gemini.png")

print(f"Image size: {img.size}")
print(f"Color mode: {img.mode}")

img.show()

img.save("new_photo.png")