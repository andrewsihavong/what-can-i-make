# Tests for some of the main program stuff
from main import clean_input


def test_clean_input():
    ingredients = "bread, cheese, butter"

    result = clean_input(ingredients)

    assert result == ["bread", "cheese", "butter"]


def test_clean_input_spaces_and_caps():
    ingredients = " Chicken, RICE, garlic "

    result = clean_input(ingredients)

    assert result == ["chicken", "rice", "garlic"]