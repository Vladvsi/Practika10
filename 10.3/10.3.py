from PIL import Image, ImageDraw , ImageFont

holidays = {"Новый год":"New_Year.jpg", "День рождения":"Birthday.jpg", "8 Марта":"8_March.jpg", "23 Февраля":"feb23.jpg", "9 Мая":"Victory_day.jpg"}


# Показываем список доступных праздников 
print("Доступные праздники:")
for h in holidays.keys():
    print(f" - {h}")

userchoise = input("\n Введите нужный праздник для получения соответствующей открытки: ")

while True:
    if userchoise in holidays:
        break
    else:
        print(f"\n Извините открытки для праздника : {userchoise} нет в списке :( ")
        exit()


name = input("Введите имя того, кого хотите поздравить: ")

img = Image.open(holidays[userchoise])
draw = ImageDraw.Draw(img)
#Жирный шрифт 

font = ImageFont.truetype("ofont.ru_Arial.ttf", 40)
    

text = f"{name}, поздравляю!"

x = 50
y = 20

# Рисуем текст
draw.text((x,y),text, fill=(255, 0, 0), font=font)

#Сохраняем в png
img.save("greeting_card.png")

print("Cохранено как greeting_card.png")
img.show()




