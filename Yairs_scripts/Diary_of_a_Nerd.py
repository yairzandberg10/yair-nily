import calendar

# קלט מהמשתמש
date = input("Enter date in dd/mm/yyyy: ")  # לדוגמה: 30/06/2025

# פיצול לפי "/"
parts = date.split("/")  # ['30', '06', '2025']

# המרה למספרים
day = int(parts[0])      # 30
month = int(parts[1])    # 6
year = int(parts[2])     # 2025

# חישוב היום בשבוע
day_number = calendar.weekday(year, month, day)
days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
day_name = days[day_number]

# פלט מסודר
print(f"The day on {day:02}/{month:02}/{year} is {day_name}.")
