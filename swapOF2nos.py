#Write a program to swapping of two number

a = int(input("Enter the fisrt number: "))
b = int(input("Enter the second number: "))

print(f"Before Swapping: {a} , {b}")

temp = a
a = b
b = temp

print(f"After Swapping: {a} , {b}")