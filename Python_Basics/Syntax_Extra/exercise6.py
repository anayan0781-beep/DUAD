number = int(input("Ingrese un número del 1 al 10: "))
if 1 <= number <= 10:
    for multiplier in range(1, 13):
        print(f"{number} x {multiplier} = {number * multiplier}")
else:
    print("El número debe estar entre 1 y 10.")
    