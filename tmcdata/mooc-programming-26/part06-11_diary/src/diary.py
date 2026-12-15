def read_file(filename: str):
    list_of_diary = []
    with open(filename) as diary :
        for line in diary:
            line = line.strip()
            list_of_diary.append(line)
    return list_of_diary
            

readbacks = read_file('diary.txt')

while True:
    print("1 - add an entry, 2 - read entries, 0 - quit")
    command = int(input("Function: "))

    if command == 1:
        entry = input('Diary entry: ')
        readbacks.append(entry)
        with open('diary.txt', 'a') as diary:
            diary.write(f'{entry}\n')
            print('Diary saved')
    elif command == 2:
        print('Entries:')
        for line in readbacks:
            print(line)
    elif command == 0:
        print('Bye now!')
        break
