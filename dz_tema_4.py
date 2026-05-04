# Завдання 1

from datetime import datetime 

# Pозраховує кількість днів між заданою датою і поточною датою
def get_days_from_today(date):
    try:
        today = datetime.today()
        another_date = datetime.strptime(date, "%Y-%m-%d")
        days_diff = (today - another_date).days
        return days_diff
    except:
        raise ValueError("Неправильний формат дати. Використовуйте 'YYYY-MM-DD'")
print(get_days_from_today('2026-12-18'))


# Завдання 2
import random

def get_numbers_ticket(min_val, max_val, quantity):
    nums = []
    if min_val >=1 and max_val<=1000 and min_val < max_val:
        nums = random.sample(range(min_val, max_val + 1), quantity)
    return sorted(nums)

print(get_numbers_ticket(2,200,6))


# Завдання 3
import re

def normalize_phone(phone_number: str):
    digits = re.sub(r"\D", "", phone_number)  # keep only digits

    if digits.startswith("38"):
        return "+" + digits
    return "+38" + digits


# Завдання 4

from datetime import datetime, date, timedelta
def get_upcoming_birthdays(users):
    today = datetime.today().date()
    result = []

    for user in users:
        birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        # birthday in current year
        birthday_this_year = birthday.replace(year=today.year)

        # if already passed, use next year
        if birthday_this_year < today:
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)

        # move weekend birthdays to next Monday
        if birthday_this_year.weekday() == 5:  # Saturday
            birthday_this_year += timedelta(days=2)
        elif birthday_this_year.weekday() == 6:  # Sunday
            birthday_this_year += timedelta(days=1)

        # keep only next 7 days
        if today <= birthday_this_year <= today + timedelta(days=7):
            result.append({
                "name": user["name"],
                "congratulation_date": birthday_this_year.strftime("%Y.%m.%d")
            })

    return result
            



    