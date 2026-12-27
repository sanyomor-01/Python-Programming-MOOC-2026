dictionary = {}

with open('dictionary.txt') as file:
    for line in file:
        parts = line.strip().split('-')
        dictionary[parts[0]] = parts[1]

while True:
    print('1 - Add word, 2 - Search, 3 - Quit')
    command = input('Function: ')

    if command == '1':
        finnish = input('The word in Finnish: ')
        english = input('The word in English: ')

        dictionary[finnish] = english

        with open('dictionary.txt', 'a') as file:
            file.write(f'{finnish}-{english}\n')
        print('Dictionary entry added')

    elif command == '2':
        search_term = input('Search term: ').lower()
        for finnish, english in dictionary.items():
            if search_term in finnish.lower() or search_term in english.lower():
                print(f'{finnish} - {english}')
    
    elif command == '3':
        print('Bye!')
        break
