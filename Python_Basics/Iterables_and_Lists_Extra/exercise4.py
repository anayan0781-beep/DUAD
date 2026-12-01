numbers = [4, 6, 8, 10]
average = sum(numbers) / len(numbers)

print(average)
above_average = []

for number in numbers:
    if number > average:
        above_average.append(number)

print(above_average)