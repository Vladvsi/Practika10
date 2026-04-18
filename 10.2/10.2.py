from PIL import Image

holydays = {"Новый год":"New_Year.jpg", "День рождения":"Birthday.jpg", "8 Марта":"8_March.jpg", "23 Февраля":"feb23.jpg", "9 Мая":"Victory_day.jpg"}


# Показываем список доступных праздников 
print("Доступные праздники:")
for h in holydays.keys():
    print(f" - {h}")

userchoise = input("\n Введите нужный праздник для получения соответствующей открытки")

if userchoise in holydays:
    filename = holydays[userchoise]
    img = Image.open(filename)
    img.show()
    print(f"\n Открытка для праздника : {userchoise} открыта на экране!")
else:
    print(f"\n Извините открытки для праздника : {userchoise} нет в списке :( ")
