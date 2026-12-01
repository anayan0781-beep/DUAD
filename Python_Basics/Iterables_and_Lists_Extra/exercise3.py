numbers = [9, 4, 7, 1, 5]
smallest = numbers[0]
for number in numbers[1:]:
    if number < smallest:
        smallest = number

print(f"El menor valor es {smallest}")