def count_vowels(text):
    vowels = "aeiouáéíóúü"
    count = 0

    for character in text.lower():
        if character in vowels:
            count += 1

    return count
text = input("Ingresá un texto: ")
total = count_vowels(text)
print(total)
