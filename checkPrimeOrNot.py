# Write a program to check whether given number is prime or Not

num = int(input("Enter number: "))
if num <= 1:
        print(f"{num} is not prime number")
else:
    if num > 1:
        for i in range(2, num):
          if num % i == 0:
            print(f"{num} not prime number")
            break
          # else:
          #      print(f"{num} is Prime Number")
          #      break
    else:
        print(f"{num} is not Prime Number")