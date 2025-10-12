# Write a program to find the year is Leap Year or not

year = int(input("Enter Year: "))

if year % 4 == 0:
    if year % 100 == 0:
        if year % 400 == 0:
            print(f"{year} is Leap Year")
        else:
            print(f"{year} Not a Leap year")
    else:
        print(f"{year} is Leap Year")
else:
    print(f"{year} Not a Leap year")
