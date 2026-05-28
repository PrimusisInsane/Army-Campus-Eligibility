from src.code import get_individual, get_tallness, get_grade

def test_individual():
    assert get_individual(17) == "Minor"
    assert get_individual(18) == "Adult"

def test_tallness():
    assert get_tallness(5.4) == "Not Eligible"
    assert get_tallness(5.5) == "Eligible"

def test_grade():
    assert get_grade(2.9) == "Not Selected"
    assert get_grade(3.0) == "Selected"