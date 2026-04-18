from PIL import Image

img = Image.open("otkrytka.jpg")

left = 5
top = 0
right = img.width - 5
bottom = img.height - 30

img_cropped = img.crop((left, top, right, bottom))
img_cropped.save("cropped_otkrytka.jpg")

print(f"Размер был: {img.size}")
print(f"Размер стал: {img_cropped.size}")
print("Cохранено: cropped_otkrytka.jpg")
