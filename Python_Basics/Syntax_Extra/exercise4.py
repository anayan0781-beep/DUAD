first_number = int(input("Ingrese el primer número: "))
second_number = int(input("Ingrese el segundo número: "))
third_number = int(input("Ingrese el tercer número: "))

total = first_number + second_number + third_number

if 30 in (first_number, second_number, third_number) or total == 30:
    print("Correcto")
else:
    print("Incorrecto")
    