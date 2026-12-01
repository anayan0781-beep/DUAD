numbers_text = input("Ingresá números enteros separados por espacios: ")
numbers = []

for value in numbers_text.split():
    numbers.append(int(value))

target_number = int(input("Ingresá el número que querés buscar: "))

count = 0

for number in numbers:
    if number == target_number:
        count += 1

print(f"El número {target_number} aparece {count} veces")