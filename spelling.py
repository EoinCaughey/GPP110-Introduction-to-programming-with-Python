import json

with open("phonetic_alphabet.json", 'r') as f:
    phoneticAlphabet = json.load(f)

word = str(input("Word?"))

lowercaseWord = word.lower()

def spelling(lowercaseWord, phoneticAlphabet):

    phoneticSpelling = []

    for char in lowercaseWord:
        if char in phoneticAlphabet:
            phoneticSpelling.append(phoneticAlphabet[char])
    return "-".join(phoneticSpelling)

result = spelling(lowercaseWord,phoneticAlphabet)
print('The phonetic spelling of',word,'is:', result)