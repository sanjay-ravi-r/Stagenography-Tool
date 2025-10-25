from PIL import Image
img = Image.open("Wallpaper.png")
pixels = img.load()

print(f"Image size: {img.size}")
print(f"Original value at (50,100): {pixels[50,100]}")

pixels[50,100] = (255,0,0)

print(f"Modified value at (50,100): {pixels[50,100]}")
img.show()

img.save("Modified.png")