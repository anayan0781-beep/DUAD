def filter_long_words(words, min_length):
    long_words = []

    for word in words:
        if len(word) > min_length:
            long_words.append(word)

    return long_words
words = ["mar", "nube", "bosque", "montaña"]
min_length = int(input("Ingresá el número de letras: "))

filtered_words = filter_long_words(words, min_length)
print(filtered_words)

