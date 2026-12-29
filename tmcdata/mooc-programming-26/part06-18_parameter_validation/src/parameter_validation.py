def new_person(name: str, age: int):
    if name == '' or (' ' not in name) or len(name) > 40:
        raise ValueError
    elif age < 0 or age > 150:
        raise ValueError
    else:
        return (name, age)