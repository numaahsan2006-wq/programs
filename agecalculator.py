from datetime import datetime , date
year = int(input("Enter the year you were born in : "))
month = int(input("Enter the month you were born in : "))
days = int(input("Enter the date you were born on : "))
todaysyear = datetime.now().year
todaysmonth = datetime.now().month
todaysdate = datetime.now().day
yeardiff = todaysyear - year
monthdiff = todaysmonth - month
daysdiff = todaysdate - days
import calendar
calendar.monthrange
noofdaysinprevious_month = calendar.monthrange(todaysyear,todaysmonth-1) 
if(todaysmonth == 1):
    todaysmonth-1==12
if(todaysyear<year):
    print("invalid input: birthyear cant be greater than todays year")

#daysdiff = noofdaysinprevious_month[1] + daysdiff

if(daysdiff < 0) : 
    daysdiff = noofdaysinprevious_month[1] + daysdiff
    monthdiff = monthdiff - 1 
    
 
if(monthdiff < 0) :
     monthdiff = 12 + monthdiff
     yeardiff = yeardiff - 1
     
print(f'you are {yeardiff}years , {monthdiff}months, {daysdiff}days old')
     
     #calmonth = 12 + month - 1 year
    
# if multiplication == "__main__":
#     print(multiplication)

    
# def multiplication(a,b,c):
#         return a*b*c
# def division(a,b):
#     return a /b     
# print(f'multiplication of 3 nos is:{multiplication(3,4,5)}')
# print(f'division of 2 nos is : {division(5,10)}')

