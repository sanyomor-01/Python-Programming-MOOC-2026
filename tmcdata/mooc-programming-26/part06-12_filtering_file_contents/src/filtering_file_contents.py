def filter_solutions():
    with open('solutions.csv') as sol_file,\
        open('correct.csv', 'w') as correct_file,\
        open('incorrect.csv', 'w') as incorrect_file:

        for line in sol_file:
            line = line.strip()

            if line == '':
                continue
            parts = line.split(';')
            name = parts[0]
            problem = parts[1]
            solution = int(parts[2])

            if '+' in problem:
                operands = problem.split('+')
                results = int(operands[0]) + int(operands[1])

            elif '-' in problem:
                operands = problem.split('-')
                results = int(operands[0]) - int(operands[1])

            if results == solution:
                correct_file.write(f'{line}\n')

            else:
                incorrect_file.write(f'{line}\n')
if __name__ == "__main__":
    filter_solutions()