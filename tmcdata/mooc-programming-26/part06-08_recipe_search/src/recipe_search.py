def read_file(filename: str) -> list:
    recipes = []

    with open('recipes1.txt') as recipe_file:
        current = []

        for line in recipe_file:
            line = line.strip()
            if line !='':
                current.append(line)
            else:
                recipe_dict = {
                'name':current[0],
                'time': int(current[1]),
                'ingredients' : current[2:]
            }
                recipes.append(recipe_dict)
                current = []

        if current:
            recipe_dict = {
                'name': current[0],
                'time': int(current[1]),
                'ingredients': current[2:]
            }
            recipes.append(recipe_dict)
    return recipes

