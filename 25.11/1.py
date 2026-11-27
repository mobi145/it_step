ukr_alphabet = "АаБбВвГгҐґДдЕеЄєЖжЗзИиІіЇїЙйКкЛлМмНнОоПпРрСсТтУуФфХхЦцЧчШшЩщЬьЮюЯя"
eng_alphabet = "AaBbCcDdEeFfGgHhIiJjKkLlMmNnOoPpQqRrSsTtUuVvWwXxYyZz"


def encrypt(text, key):
    result = []
    for i in text:
        if i in ukr_alphabet:
            index = ukr_alphabet.index(i)
            new_index = (index + (key * 2)) % len(ukr_alphabet)
            result.append(ukr_alphabet[new_index])
        elif i in eng_alphabet:
            index = eng_alphabet.index(i)
            new_index = (index + (key * 2)) % len(eng_alphabet)
            result.append(eng_alphabet[new_index])
        else:
            result.append(i)

    return "".join(result)


def decrypt(text, key):
    result = []
    for i in text:
        if i in ukr_alphabet:
            index = ukr_alphabet.index(i)
            new_index = (index - (key * 2)) % len(ukr_alphabet)
            result.append(ukr_alphabet[new_index])
        elif i in eng_alphabet:
            index = eng_alphabet.index(i)
            new_index = (index - (key * 2)) % len(eng_alphabet)
            result.append(eng_alphabet[new_index])
        else:
            result.append(i)

    return "".join(result)


a = input("Введіть повідомлення: ")
key = int(input("Введіть ключ (число): "))

secret_message = encrypt(a, key)
print("Зашифровано:", secret_message)

print("Розшифровано:", decrypt(secret_message, key))