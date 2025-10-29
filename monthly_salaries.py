def total_salary(path):
    try:
        with open(path, encoding="utf-8") as file:
            salaries = [float(line.strip().split(",")[1]) for line in file if "," in line]

        total = sum(salaries)
        average = total / len(salaries) if salaries else 0

        return total, average

    except FileNotFoundError:
        print("Помилка: файл не знайдено.")
        return 0, 0
    except Exception as e:
        print(f"Сталася помилка: {e}")
        return 0, 0


# Виклик функції
total, average = total_salary("home-work/goit-pycore-hw-04/salary_file.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
