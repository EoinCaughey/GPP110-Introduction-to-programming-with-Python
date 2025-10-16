
wordToReplace = str(input("Word to replace: "))
wordReplaceWith = str(input("Replace with: "))

with open('short_story.txt', 'r') as f:
    content = f.read()

newContent = content.replace(wordToReplace,wordReplaceWith)

with open('short_story.txt', 'w') as f:
    f.write(newContent)