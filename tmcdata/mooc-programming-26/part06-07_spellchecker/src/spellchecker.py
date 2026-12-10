word_list = []

with open("wordlist.txt") as wordlist:
    for word in wordlist:
        word = word.strip().lower()
        word_list.append(word)

text = input('Write text: ')
words = text.split()

sentence = ""
for word in words:
    if word.lower() in word_list:
        sentence = sentence + f"{word} "
    else:
        sentence = sentence + f"*{word}* "
print(sentence.strip())