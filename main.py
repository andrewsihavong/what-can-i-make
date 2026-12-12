# Main program stuff
from recipes import fetch_api_recipes, fetch_recipe_details, load_recipes
from matcher import find_matches


# cleans up what the user typed
def clean_input(ingredients):
    ingredient_list = ingredients.split(",")
    clean_ingredients = []

    for ingredient in ingredient_list:
        clean_ingredients.append(ingredient.strip().lower())

    return clean_ingredients


# checks for invalid or unsafe characters
def valid_input(ingredients):
    allowed_characters = (
        "abcdefghijklmnopqrstuvwxyz"
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        "0123456789 ,-'%"
    )

    for character in ingredients:
        if character not in allowed_characters:
            return False

    return True


def get_cuisine(choice):

    if choice == "2":
        return "Italian"

    if choice == "3":
        return "Mexican"

    if choice == "4":
        return "Asian"

    if choice == "5":
        return "American"

    return ""


def choose_cuisine():
    print("Choose a cuisine:")
    print("1. Any")
    print("2. Italian")
    print("3. Mexican")
    print("4. Asian")
    print("5. American")

    choice = input("Enter a number: ")

    return get_cuisine(choice)


# lets the user pick a recipe
def select_recipe(matches):
    choice = input("Please select a recipe by entering the name: ")
    selected_recipe = None

    while selected_recipe is None:

        for recipe in matches:

            if choice.strip().lower() == recipe["name"].lower():
                selected_recipe = recipe
                break

        if selected_recipe is None:
            print("Invalid selection. Please choose a recipe from the list.")
            choice = input("Enter the name of a recipe: ")

    return selected_recipe


# shows the recipe info
def show_recipe(recipe):
    print("You have selected: " + recipe["name"])
    print("Ingredients:")

    for ingredient in recipe["ingredients"]:
        print("- " + ingredient)

    if "instructions" in recipe and len(recipe["instructions"]) > 0:
        print("Instructions:")
        step_number = 1

        for step in recipe["instructions"]:
            print(str(step_number) + ". " + step)
            step_number = step_number + 1

    else:
        print("No instructions available.")


# runs everything
def main():
    print("What Can I Make?")

    ingredients = input("Enter your ingredients separated by commas: ")

    if ingredients.strip() == "":
        print("You did not enter any ingredients.")
        return

    if not valid_input(ingredients):
        print("Invalid or unsafe ingredient input.")
        return

    clean_ingredients = clean_input(ingredients)

    cuisine = choose_cuisine()

    # try the api first
    matches = fetch_api_recipes(clean_ingredients, cuisine)

    # use local recipes if the api doesnt work or finds nothing
    if matches is None or len(matches) == 0:
        print("Using local recipes instead.")
        recipes = load_recipes()
        matches = find_matches(clean_ingredients, recipes)

    if len(matches) == 0:
        print("No matching recipes found.")
        print("Try entering different ingredients.")
        return

    print("Here are all the recipes you can make!")

    for recipe in matches:
        print("- " + recipe["name"])

    selected_recipe = select_recipe(matches)

    # get the full recipe if it came from the api
    if "id" in selected_recipe:
        details = fetch_recipe_details(selected_recipe["id"])

        if details is not None:
            selected_recipe = details

    show_recipe(selected_recipe)


if __name__ == "__main__":
    main()
