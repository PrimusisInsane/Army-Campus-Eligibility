def get_individual(age):
    if age >= 18:
        return "Adult"
    else:
        return "Minor"


def get_tallness(height):
    if height >= 5.5:
        return "Eligible"
    else:
        return "Not Eligible"


def get_grade(gpa):
    if gpa >= 3.0:
        return "Selected"
    else:
        return "Not Selected"