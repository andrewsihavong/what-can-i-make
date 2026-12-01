# Recipe data stuff goes here
# This file loads recipes from recipes.json and from the Spoonacular API.

import json
import os

import requests
from dotenv import load_dotenv


load_dotenv()

API_URL = "https://api.spoonacular.com/recipes/findByIngredients"


def load_recipes():
    """Load recipes from the recipes.json file."""

    with open("data/recipes.json", "r") as file:
        recipes = json.load(file)

    return recipes


def fetch_api_recipes(ingredients, max_results=10):
    """Fetch recipes from the Spoonacular API."""

    api_key = os.environ.get("SPOONACULAR_API_KEY")

    if not api_key:
        print("Spoonacular API key not found.")
        return None

    params = {
        "apiKey": api_key,
        "ingredients": ",".join(ingredients),
        "number": max_results,
        "ranking": 1,
        "ignorePantry": True,
    }

    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=5
        )

        if response.status_code == 402:
            print("The daily limit for the Spoonacular API has been exceeded.")
            return None

        response.raise_for_status()
        data = response.json()

    except (requests.exceptions.RequestException, ValueError):
        print("Could not get recipes from the Spoonacular API.")
        return None

    # Convert API recipes into our recipe format
    recipes = []

    for item in data:
        used = [
            ing["name"].lower()
            for ing in item.get("usedIngredients", [])
        ]

        missed = [
            ing["name"].lower()
            for ing in item.get("missedIngredients", [])
        ]

        # Only show recipes if the user has all the ingredients
        if len(missed) == 0:
            recipes.append({
                "name": item["title"],
                "ingredients": used,
                "missing": missed,
            })

    return recipes
