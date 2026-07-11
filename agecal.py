from datetime import datetime
import calendar

# Input
year = int(input("Enter the year you were born in: "))
month = int(input("Enter the month you were born in: "))
day = int(input("Enter the date you were born on: "))

# Today's date
today = datetime.now()
todaysyear = today.year
todaysmonth = today.month
todaysday = today.day

# Initial differences
yeardiff = todaysyear - year
monthdiff = todaysmonth - month
daysdiff = todaysday - day

# Find the previous month and year
if todaysmonth == 1:
    prev_month = 12
    prev_year = todaysyear - 1
else:
    prev_month = todaysmonth - 1
    prev_year = todaysyear

# Number of days in the previous month
days_in_prev_month = calendar.monthrange(prev_year, prev_month)[1]

# Adjust days if negative
if daysdiff < 0:
    daysdiff += days_in_prev_month
    monthdiff -= 1

# Adjust months if negative
if monthdiff < 0:
    monthdiff += 12
    yeardiff -= 1

# Output
print(f"\nYou are {yeardiff} years, {monthdiff} months, and {daysdiff} days old.")