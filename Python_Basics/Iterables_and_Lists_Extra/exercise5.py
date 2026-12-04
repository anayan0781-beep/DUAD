words = []

for position in range(1, 6):
    word = input(f"Ingresá la palabra {position}: ")
    words.append(word)

long_words = []

for word in words:
    if len(word) > 4:
        long_words.append(word)

print(long_words)