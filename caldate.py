#Write a Program to Print Calendar
import calendar
year = int(input("Enter Year: "))
month = int(input("Enter Month: "))

cal = calendar.month(year,month)
print(f"{cal}")