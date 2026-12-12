k = int(input("Позиция от 1 до 180: "))
pair = (k - 1) // 2 + 1
number = 9 + pair
tens = number // 10
units = number % 10
digit = tens * (k % 2) + units * (1 - k % 2)

print(f"Пара: {pair}")
print(f"Число: {number}")
print(f"Цифра: {digit}")

