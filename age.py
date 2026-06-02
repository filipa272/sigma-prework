from datetime import date


def age_calculation(given_date):

    today = date.today()

    age = int(today.year - given_date.year)
    age_months = int(given_date.month - today.month)
    age_days = int(given_date.day - today.day)

    if age <= 0:
        return f" Anyone born on this given date will be turning 1 this year."
    elif age_months < 0:

        return f" Anyone born on the given date is {age} year(s) old."

    elif age_months == 0:
        if age_days == 0:
            return f" Anyone born on the given date is {age} year(s) old."
        elif age_days < 0:
            return f" Anyone born on the given date is {age - 1} year(s) old."
        else:
            return f" Anyone born on the given date will be turn 1 this year."
    elif age_months < 0:
        return f" Anyone born on the given date is {age} year(s) old."
    elif age_months > 0:
        return f" Anyone born on the given date is {age - 1} year(s) old."

    else:
        return f" Anyone born on this given date will be turning 1 this year."


print(age_calculation(date(1995, 10, 24)))
print(age_calculation(date(1996, 4, 10)))
print(age_calculation(date(2025, 6, 2)))
print(age_calculation(date(2025, 6, 4)))
print(age_calculation(date(2026, 6, 1)))
