def filter_incorrect():
    with open('lottery_numbers.csv') as file, open('correct_numbers.csv', 'w') as correct_file:
        for line in file:
            parts = line.strip().split(';')
            if len(parts) != 2:
                continue
            week = parts[0].split(' ')
            if len(week) != 2:
                continue

            try:
                int(week[1])
            except ValueError:
                continue

            numbers = parts[1].split(',')
            if len(numbers) != 7:
                continue

            try:
                numbers = [int(number) for number in numbers]
            except ValueError:
                continue

            if any(number < 1 or number > 39 for number in numbers):
                continue
            if len(numbers) != len(set(numbers)):
                continue
            correct_file.write(line)
    
