from main import clean_input, get_cuisine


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