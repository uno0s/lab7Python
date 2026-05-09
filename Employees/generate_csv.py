import csv
import random
from datetime import date
from faker import Faker

fake = Faker('uk_UA')

male_patronymics = [
    "Олександрович", "Миколайович", "Володимирович", "Іванович", "Петрович",
    "Сергійович", "Вікторович", "Анатолійович", "Михайлович", "Васильович",
    "Олексійович", "Григорович", "Степанович", "Юрійович", "Дмитрович",
    "Андрійович", "Богданович", "Тарасович", "Євгенович", "Максимович"
]

female_patronymics = [
    "Олександрівна", "Миколаївна", "Володимирівна", "Іванівна", "Петрівна",
    "Сергіївна", "Вікторівна", "Анатоліївна", "Михайлівна", "Василівна",
    "Олексіївна", "Григорівна", "Степанівна", "Юріївна", "Дмитрівна",
    "Андріївна", "Богданівна", "Тарасівна", "Євгенівна", "Максимівна"
]

records = []

for _ in range(300):
    records.append({
        "gender": "Чоловіча",
        "last_name": fake.last_name_male(),
        "first_name": fake.first_name_male(),
        "patronymic": random.choice(male_patronymics)
    })

for _ in range(200):
    records.append({
        "gender": "Жіноча",
        "last_name": fake.last_name_female(),
        "first_name": fake.first_name_female(),
        "patronymic": random.choice(female_patronymics)
    })

random.shuffle(records)

start_date = date(1946, 1, 1)
end_date = date(2011, 12, 31)

csv_data = []
for r in records:
    bday = fake.date_between_dates(date_start=start_date, date_end=end_date)
    address = fake.address().replace('\n', ', ')
    csv_data.append([
        r["last_name"],
        r["first_name"],
        r["patronymic"],
        r["gender"],
        bday.strftime("%Y-%m-%d"),
        fake.job(),
        fake.city(),
        address,
        fake.phone_number(),
        fake.email()
    ])

with open("employees.csv", mode="w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "Прізвище", "Ім'я", "По батькові", "Стать", "Дата народження",
        "Посада", "Місто проживання", "Адреса проживання", "Телефон", "Email"
    ])
    writer.writerows(csv_data)