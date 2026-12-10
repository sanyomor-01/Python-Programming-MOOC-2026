def read_file(filename: str) -> list:
    recipes = []

    with open(filename) as recipe_file:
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

# searching for recipe by name
def search_by_name(filename, word):
    recipes = read_file(filename)

    found = []
    for recipe in recipes:
        if word.lower() in recipe['name'].lower():
            found.append(recipe["name"])
    return found

# search by time
def search_by_time(filename, prep_time:int):
    recipes = read_file(filename)

    found = []
    for recipe in recipes:
        if  recipe['time'] <= prep_time:
            found.append(f"{recipe['name']}, preparation time {recipe['time']} min")
    return found
    

# search by ingredient
def search_by_ingredient(filename: str, ingredient: str):
    recipes = read_file(filename)

    found =[]
    for recipe in recipes:
        if ingredient in recipe['ingredients']:
            found.append(f"{recipe['name']}, preparation time {recipe['time']} min")
    return found

