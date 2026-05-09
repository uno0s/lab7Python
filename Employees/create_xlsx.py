import csv
from datetime import datetime
import openpyxl

def calculate_age(dob_str):
    dob = datetime.strptime(dob_str, "%Y-%m-%d").date()
    today = datetime.today().date()
    return today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))

def create_xlsx():
    try:
        with open("employees.csv", "r", encoding="utf-8") as file:
            reader = csv.reader(file)
            data = list(reader)
    except Exception:
        print("Повідомлення про відсутність, або проблеми при відкритті файлу CSV")
        return

    wb = openpyxl.Workbook()
    
    sheet_names = ["all", "younger_18", "18-45", "45-70", "older_70"]
    sheets = {}
    
    for name in sheet_names:
        if name == "all":
            ws = wb.active
            ws.title = name
        else:
            ws = wb.create_sheet(title=name)
        
        ws.append(["№", "Прізвище", "Ім'я", "По батькові", "Дата народження", "Вік"])
        sheets[name] = ws

    categories = {
        "all": [],
        "younger_18": [],
        "18-45": [],
        "45-70": [],
        "older_70": []
    }

    if len(data) > 1:
        for row in data[1:]:
            if len(row) < 5:
                continue
                
            last_name = row[0]
            first_name = row[1]
            patronymic = row[2]
            dob_str = row[4]
            
            try:
                age = calculate_age(dob_str)
            except ValueError:
                continue
            
            record = [last_name, first_name, patronymic, dob_str, age]
            
            categories["all"].append(record)
            
            if age < 18:
                categories["younger_18"].append(record)
            elif 18 <= age <= 45:
                categories["18-45"].append(record)
            elif 45 < age <= 70:
                categories["45-70"].append(record)
            else:
                categories["older_70"].append(record)

    for cat_name, records in categories.items():
        ws = sheets[cat_name]
        for idx, record in enumerate(records, start=1):
            ws.append([idx] + record)

    try:
        wb.save("employees.xlsx")
        print("Ok")
    except Exception:
        print("Повідомлення про неможливість створення XLSX файлу")

if __name__ == "__main__":
    create_xlsx()