from datetime import date, time, datetime

today = date.today()
now = datetime.now()
print("your calender")
print("today is ",today)
print("\nCurrent date and time is", now)

print("\nDate components", today.month,"/", today.day,"/", today.year)