with open("notes.txt", "r") as file:
    text = file.read()

word = input("Enter the word to search: ")

if word.lower() in text.lower():
    print("Word found.")
else:
    print("Word not found.")
