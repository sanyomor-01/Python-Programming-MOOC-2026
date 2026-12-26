def find_words(search_term: str):
    word_list = []
    matches = []
    search_term = search_term.lower()

    with open('words.txt') as words:
        for word in words:
            word = word.strip().lower()
            word_list.append(word)

    for word in word_list:
        # starts with *
        if search_term.startswith('*'):
            term = search_term[1:]
            if word.endswith(term):
                matches.append(word)
        # ends with *
        elif search_term.endswith('*'):
            term = search_term[:-1]
            if word.startswith(term):
                matches.append(word)
        # has no *.
        else:
            if len(word) != len(search_term):
                continue
            match = True

            for i in range(len(search_term)):
                if search_term[i] != '.' and search_term[i] != word[i]:
                    match = False
                    break
            if match:
                matches.append(word)
    return matches



if __name__ == '__main__':
    print(find_words('*cat'))
