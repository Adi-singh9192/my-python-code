# Write a program to check whether number is Positive, negative or Zero

a = int(input("Enter the number: "))
if a > 0:
    print(f"{a} is Positive")
elif a == 0:
    print(f"{a} is Zero")
else:
    print(f"{a} is Negative")