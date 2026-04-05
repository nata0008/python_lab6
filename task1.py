def custom_sort(word):
    word = word.lower()
    ukr_alpha = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
    eng_alpha = "abcdefghijklmnopqrstuvwxyz"
    
    weight = []
    for char in word:
        if char in ukr_alpha:
            weight.extend([1, ukr_alpha.index(char)])
        elif char in eng_alpha:
            weight.extend([2, eng_alpha.index(char)])
        else:
            weight.extend([3, ord(char)])
            
    return weight

with open("text.txt", "r", encoding="utf-8") as file:
    text = file.read()

words = []
for w in text.split():
    clean_w = w.strip(".,!?\"'()[]{}")
    if clean_w:
        words.append(clean_w)

print("Вхідний список слів:")
print(words)

sorted_words = sorted(words, key=custom_sort)

print("\nВідсортований список:")
print(sorted_words)