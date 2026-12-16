month28 = 28
month30 =30
month31 = 31
for month28_count in range(0,13):
    for month30_count in range(0,13):
        for month31_count in range(0,13):
            total_days = (month28*month28_count)+(month30*month30_count)+(month31*month31_count)
            if total_days == 365:
                print("Комбинация 365 дней")
                print(f"Месяцев по 28 дней = {month28_count}")
                print(f"Месяцев по 30 дней = {month30_count}")
                print(f"Месяцев по 31 дней = {month31_count}")