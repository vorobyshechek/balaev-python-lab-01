import math

a = float(input("Сторона a: "))
b = float(input("Сторона b: "))

perimeter = 2 * (a + b)
diagonal = math.sqrt(a * a + b * b)
print(f"Периметр: {perimeter:.2f}")
print(f"Диагональ: {diagonal:.2f}")

