# Tests for some of the main program stuff
from main import clean_input, get_cuisine, valid_input


def test_clean_input():
    ingredients = "bread, cheese, butter"

    result = clean_input(ingredients)

    assert result == ["bread", "cheese", "butter"]


def test_clean_input_spaces_and_caps():
    ingredients = " Chicken, RICE, garlic "

    result = clean_input(ingredients)

    assert result == ["chicken", "rice", "garlic"]


def test_mexican_cuisine():
    result = get_cuisine("3")

    assert result == "Mexican"


def test_any_cuisine():
    result = get_cuisine("1")

    assert result == ""


def test_valid_ingredient_input():
    ingredients = "chicken, rice, 2% milk"

    result = valid_input(ingredients)

    assert result is True


def test_invalid_ingredient_input():
    ingredients = "<script>"

    result = valid_input(ingredients)

    assert result is False