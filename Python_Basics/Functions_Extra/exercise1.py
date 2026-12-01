def count_character(text, character):
    count = 0

    for current_character in text:
        if current_character == character:
            count += 1

    return count

text = input("Ingresá un texto: ")
character = input("Ingresá el carácter que deseás buscar: ")

total = count_character(text, character)
print(f"El carácter '{character}' aparece {total} veces.")