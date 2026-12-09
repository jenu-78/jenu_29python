import time
import datetime
now = datetime.datetime.now()
print("Current date and time:", now)
print("Current year:", now.year)
print("Month of the year:", now.month)
print("Week number of the year:", now.strftime("%U"))
print("Weekday of the week:", now.strftime("%A"))
print("Day of year:", now.strftime("%j"))
print("Day of the month:", now.day)
print("Day of week:", now.strftime("%w"))