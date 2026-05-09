import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

def analyze_csv():
    try:
        df = pd.read_csv("employees.csv", encoding="utf-8")
        print("Ok")
    except Exception:
        print("Повідомлення про відсутність, або проблеми при відкритті файлу CSV")
        return

    today = datetime.today()
    df['Дата народження'] = pd.to_datetime(df['Дата народження'])
    df['Вік'] = df['Дата народження'].apply(lambda dob: today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day)))

    def categorize_age(age):
        if age < 18:
            return "younger_18"
        elif 18 <= age <= 45:
            return "18-45"
        elif 45 < age <= 70:
            return "45-70"
        else:
            return "older_70"
            
    df['Категорія'] = df['Вік'].apply(categorize_age)

    gender_counts = df['Стать'].value_counts()
    print("\nРозподіл за статтю:")
    print(gender_counts.to_string())
    
    plt.figure(figsize=(6, 6))
    gender_counts.plot(kind='pie', autopct='%1.1f%%', startangle=90, colors=['#66b3ff', '#ff9999'])
    plt.title("Розподіл співробітників за статтю")
    plt.ylabel("")
    plt.show()

    age_counts = df['Категорія'].value_counts()
    print("\nРозподіл за віковими категоріями:")
    print(age_counts.to_string())

    plt.figure(figsize=(8, 6))
    age_counts.plot(kind='bar', color='skyblue', edgecolor='black')
    plt.title("Кількість співробітників за віковими категоріями")
    plt.xlabel("Вікова категорія")
    plt.ylabel("Кількість")
    plt.xticks(rotation=0)
    plt.show()

    gender_age_counts = pd.crosstab(df['Категорія'], df['Стать'])
    print("\nРозподіл статі за категоріями:")
    print(gender_age_counts.to_string())

    gender_age_counts.plot(kind='bar', figsize=(10, 6), edgecolor='black')
    plt.title("Розподіл статі в кожній віковій категорії")
    plt.xlabel("Вікова категорія")
    plt.ylabel("Кількість")
    plt.xticks(rotation=0)
    plt.legend(title='Стать')
    plt.show()

if __name__ == "__main__":
    analyze_csv()