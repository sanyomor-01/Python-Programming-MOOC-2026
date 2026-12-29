def read_input(string,lower,upper):
    while True:
        try:
            input_str = input(string)
            number = int(input_str)
            if number > lower and number < upper:
                return number
        except ValueError:
            pass
        print(f"You must type in an integer between {lower} and {upper}")


if __name__ == '__main__':
    number = read_input("Please type in a number: ", 5, 10)
    print("You typed in:", number)