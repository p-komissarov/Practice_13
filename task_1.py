VOWELS = "аеёиоуыэюя"
CONSONANTS = "бвгджзйклмнпрстфхцчшщ"

def count_vowels_and_consonants(sentence):

    sentence = sentence.lower()

    count_vowels = 0
    count_consonants = 0
    
    for char in sentence:
        if char in VOWELS:
            count_vowels += 1
        elif char in CONSONANTS:
            count_consonants += 1
        else: 
            continue
    
    print(f"Количество согласных: {count_consonants}\nКоличество гласных: {count_vowels}")

sentence = input("Введите предложение: ")
count_vowels_and_consonants(sentence)