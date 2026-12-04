seconds = int(input("Ingrese el tiempo en segundos: "))
target_seconds = 10 * 60
if seconds < target_seconds:
    print(target_seconds - seconds)
elif seconds > target_seconds:
    print("Mayor")
else:
    print("Igual")