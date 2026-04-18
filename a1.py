from datetime import date , time ,datetime
today = date.today()
print("Today s date- " ,today)
print("Date components are", today.day,"/",today.month,"/",today.year)

now = datetime.now()
print("Current date and time-",now)