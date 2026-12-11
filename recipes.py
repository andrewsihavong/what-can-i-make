# Recipe data stuff
# loads local recipes and gets recipes from spoonacular

import json
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://api.spoonacular.com/recipes/complexSearch"


# loads the recipes we have saved
def load_recipes():
    with open("data/recipes.json", "r") as file:
        recipes = json.load(file)

    return recipes


# gets recipe matches from spoonacular
def fetch_api_recipes(ingredients, cuisine="", max_results=5):
    api_key = os.environ.get("SPOONACULAR_API_KEY")

    if not api_key:
        print("Spoonacular API key not found.")
        return None

    params = {
        "apiKey": api_key,
        "includeIngredients": ",".join(ingredients),
        "number": max_results,
        "sort": "min-missing-ingredients",
        "fillIngredients": True,
        "ignorePantry": True
    }

    # only use cuisine if they picked one
    if cuisine != "":
        params["cuisine"] = cuisine

    try:
        response = requests.get(API_URL, params=params, timeout=5)

        if response.status_code == 402:
            print("The daily limit for the Spoonacular API has been exceeded.")
            return None

        response.raise_for_status()
        data = response.json()

    except (requests.exceptions.RequestException, ValueError):
        print("Could not get recipes from the Spoonacular API.")
        return None

    recipes = []

    for item in data.get("results", []):
        used = []
        missed = []

        for ingredient in item.get("usedIngredients", []):
            used.append(ingredient["name"].lower())

        for ingredient in item.get("missedIngredients", []):
            missed.append(ingredient["name"].lower())

        # dont show recipes that are way too far off
        if len(missed) <= 2 and len(used) >= 2:
            recipes.append({
                "id": item["id"],
                "name": item["title"],
                "ingredients": used,
                "missing": missed
            })

    return recipes


# gets the full recipe after they pick one
def fetch_recipe_details(recipe_id):
    api_key = os.environ.get("SPOONACULAR_API_KEY")

    if not api_key:
        print("Spoonacular API key not found.")
        return None

    url = "https://api.spoonacular.com/recipes/" + str(recipe_id)
    url = url + "/information"

    params = {
        "apiKey": api_key,
        "includeNutrition": False
    }

    try:
        response = requests.get(url, params=params, timeout=5)

        if response.status_code == 402:
            print("The daily limit for the Spoonacular API has been exceeded.")
            return None

        response.raise_for_status()
        data = response.json()

    except (requests.exceptions.RequestException, ValueError):
        print("Could not get recipe details.")
        return None

    ingredients = []

    for ingredient in data.get("extendedIngredients", []):
        ingredients.append(ingredient["original"])

    instructions = []
    recipe_steps = data.get("analyzedInstructions", [])

    if len(recipe_steps) > 0:

        for step in recipe_steps[0]["steps"]:
            instructions.append(step["step"])

    return {
        "id": recipe_id,
        "name": data["title"],
        "ingredients": ingredients,
        "instructions": instructions
    }
