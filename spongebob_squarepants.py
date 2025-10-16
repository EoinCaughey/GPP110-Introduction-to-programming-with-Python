
Input = input("Input a word: ")

Output = []

for i, character in enumerate(Input):
    if i % 2 == 0:
        Input.replace(character, character.upper())

