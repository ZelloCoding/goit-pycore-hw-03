from datetime import datetime, timedelta
import random
import re

def get_days_from_today(date: str) -> int:

    try:
        # конвертування рядка в дату
        input_date = datetime.strptime(date, "%Y-%m-%d").date()
        # сьогоднішня дата
        today = datetime.today().date()
        # Різниця дат
        delta = input_date - today
        # У кейсі коли вхідна дата - минуле, фіксимо від'ємне число.
        return abs(delta.days)
    except ValueError:
        # обробка некоректного формату дати
        raise ValueError("Неправильний формат дати. Використовуйте формат 'YYYY-MM-DD'.")


print(get_days_from_today("2025-10-08"))

def get_numbers_ticket(min: int, max: int, quantity: int) -> list:

    # Перевірка валідності параметрів
    if (
            not (1 <= min <= max <= 1000)
            or not (0 < quantity <= (max - min + 1))
    ):
        return []

    # Генеруємо унікальні числа та сортуємо їх
    numbers = random.sample(range(min, max + 1), quantity)
    return sorted(numbers)

print(get_numbers_ticket(5, 40, 6))

def normalize_phone(phone_number: str) -> str:

    # Видаляємо всі зайві символи, залишаючи лише цифри та '+' за допомогою регулярки
    cleaned = re.sub(r"[^\d+]", "", phone_number)

    # Нормалізуємо до міжнародного формату
    if cleaned.startswith("+"):
        return cleaned
    elif cleaned.startswith("380"):
        return f"+{cleaned}"
    elif cleaned.startswith("0"):
        return f"+38{cleaned}"
    else:
        # Якщо формат зовсім інший, теж додаємо +38
        return f"+38{cleaned}"

raw_numbers = [
    "067\\t123 4567",
    "(095) 234-5678\\n",
    "+380 44 123 4567",
    "380501234567",
    " +38(050)123-32-34",
    " 0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11 ",
]

sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
print("Нормалізовані номери телефонів для SMS-розсилки:", sanitized_numbers)

def get_upcoming_birthdays(members: list) -> list:

    today = datetime.today().date()
    upcoming = []

    for member in members:
        birthday = datetime.strptime(member["birthday"], "%Y.%m.%d").date()
        birthday_this_year = birthday.replace(year=today.year)

        # Якщо дата минула, беремо наступний рік
        if birthday_this_year < today:
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)

        delta_days = (birthday_this_year - today).days

        # Перевіряємо, чи день народження у межах 7 днів і не на вихідний
        if 0 <= delta_days <= 7 and birthday_this_year.weekday() < 5:  # 0-4 → пн-пт
            upcoming.append({
                "name": member["name"],
                "congratulation_date": birthday_this_year.strftime("%Y.%m.%d")
            })

    return upcoming

members = [
    {"name": "John Doe", "birthday": "1985.10.23"},
    {"name": "Jane Smith", "birthday": "1990.10.25"}
]

upcoming_birthdays = get_upcoming_birthdays(members)
print("Список привітань на цьому тижні:", upcoming_birthdays)

