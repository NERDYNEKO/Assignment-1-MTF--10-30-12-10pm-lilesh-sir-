#Name: Nabonita Roy
#enrollment - 0176AL231073
#Batch-A MTF
#Batch time : 10:30am


#Q1)Write a program to check whether a number is even or odd.

m=int(input("enter the number "))
elif m%2==0:
    print("number is even")
elif m%2!=0:
    print("number is odd")
else:
    print("NOT NUMBER")


#Q2)Write a program to check whether a number is positive, negative, or zero.

m=int(input("enter the number "))
if m==0:
    print("number is zero")
elif m>0:
    print("Number is positive")
else:
    print("number is negative")
    
#Q3)Write a program to check if a given year is a leap year or not.
    
year = int(input("Enter year: "))
if year%4==0 and year%100!=0:
    print(f"{year} is leap year")
elif year%400==0:
    print(f"{year} is leap year")
else:
    print(f"{year} is not leap year")

#Q4)Write a program to find the greatest of two numbers.

m=int(input("Enter the m: "))
n=int(input("Enter the n: "))
if m<n:
    print(f"{n} is greater than {m}")
elif m==n:
    print(f"{m} and {n} are same")
else:
    print(f"{m} is greater than {n}")

#Q5)Write a program to check whether a person is eligible to vote (age >= 18).
    
age=int(input("Enter the age of person: "))
if age>=18:
    print("person is elligible to vote")
else:
    print("person is not elligible to vote ")
    
#Q6) Write a program to check whether a given character is a vowel or consonant.
    m=input("Enter the character: ")
if m in ['a','e','i','o','u']:
    print(f"{m} is vowel")
else:
    print(f"{m} is consonant")
    
#Q7)Write a program to check if a number is divisible by 5.

m=int(input("Enter the number: "))
if m%5==0:
    print(f"{m} is divisible by 5")
else:
    print(f"{m} is not divible by 5")

#Q8)Write a program to determine whether a given number is a single-digit, two-digit, or more than two-digit number.

m=int(input("Enter the number: "))
if m in range(0,10):
    print(f"{m} is single digit number")
elif m in range(10,99):
    print(f"{m} is a double digit number")
elif m in range(100,999):
    print(f"{m} is a three digit number")
else:
    print(f"{m} is a more than 3 digit number")
    
#Q9)Write a program to check whether a student has passed or failed (passing marks = 40).

m=int(input("Enter the marks: "))
if m==0 or m>100:
    print("invalid marks")
elif m<40:
    print("person have failed the exam")
else:
    print("person has passed the exam")

#Q10) Write a program to find whether the entered number is a multiple of both 3 and 7.

m=int(input("Enter the marks: "))
if m%3==0 and m%7==0:
    print(f"{m} is divible by both 3 and 7")
else:
    print(f"{m} is not divisible by both 3 and 7")

#Ladder If & Nested If:
#Q11. Write a program to find the greatest among three numbers.m=int(input("Enter the number: "))
    
n=int(input("Enter the number: "))
p=int(input("Enter the number: "))
if m>n and m>p:
    print(f"{m} is the greatest number")
elif n>m and n>p:
    print(f"{n} is the greatest number")
else:
    print(f"{p} is the greatest number")
    
#Q12.Write a program to classify a person based on age: Child (<13), Teenager (13-19), Adult (20-59), Senior (60+).

age=int(input("Enter the number: "))
if age<=13:
    print("child")
elif 13<=age<=19:
    print("teenager")
elif 20<=age<=59:
    print("Adult")
elif age>=60:
    print("Senior")
else:
    print("invalid age")

#Q13.Write a program to assign grades based on marks:90-100: A,75-89: B,50-74: C,35-49: D,<35: Fail.

grades=int(input("Enter the number: "))
if 90<=grades<=100:
    print("A")
elif 75<=grades<=89:
    print("B")
elif 50<=grades<=74:
    print("C")
elif 49<=grades<=35:
    print("D")
else:
    print("fail")

#Q14)Write a program to check the type of triangle (equilateral, isosceles, or scalene) based on sides.

side1=int(input("Enter the number : "))
side2=int(input("Enter the number : "))
side3=int(input("Enter the number : "))
if side1==side2==side3:
    print("its a equilateral triangle")
elif side1==side2 or side2==side3 or side3==side1:
    print("its a isosceles triangle")
else:
    print("its a scalence traingle ")

#Q15)Write a program to check if a character is uppercase, lowercase, digit, or special symbol
    
char=input("Enter the char : ")
if char.isupper():
    print(f"{char} is uppercase")
elif char.islower():
    print(f"{char} is lowercase")
elif char.isdigit():
    print(f"{char} is a digit")
else:
    print("char is special symbol")

#Q16)Write a program to calculate electricity bill based on units: Up to 100 units: ₹5 per unit,101–200 units: ₹7 per unit,Above 200 units: ₹10 per unit.

units = int(input("Enter the number of electricity units: "))

if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = 100 * 5 + (units - 100) * 7
else:
    bill = 100 * 5 + 100 * 7 + (units - 200) * 10

print(f"electricity bill is: {bill}")


    
#Q17)Write a program to determine the largest of four numbers using nested if.

num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))
num3 = int(input("Enter num3: "))
num4 = int(input("Enter num4: "))

if num1 == num2 == num3 == num4:
    print("All numbers are same")

else:
    if num1 > num2:
        if num1 > num3:
            if num1 > num4:
                print(f"{num1} is the greatest")
            else:
                print(f"{num4} is the greatest")
        elif num3 > num4:
            print(f"{num3} is the greatest")
        else:
            print(f"{num4} is the greatest")

    elif num2 > num3:
        if num2 > num4:
            print(f"{num2} is the greatest")
        else:
            print(f"{num4} is the greatest")

    elif num3 > num4:
        print(f"{num3} is the greatest")
    else:
        print(f"{num4} is the greatest")

#Q18)Write a program to check if a given year is a century year and also a leap year.

year=int(input("Enter the year :"))
if year%100==0 :
    if year%400==0:
       print(f"{year} is a leap year and century year")
else:
    print("not a leap year")

#Q19)Write a program to classify BMI value: Underweight (<18.5), Normal (18.5-24.9), Overweight (25-29.9),Obese (30+).

weight=int(input("Enter the weight :"))
if weight<18.5:
    print("Underweight")
elif 18.5<=weight<=24.9:
    print("normal")
elif 25<=weight<=29.9:
    print("overweight")
else:
    print("obese")
    
#Q20) Write a program to display the smallest number among three using nested if.

num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))
num3 = int(input("Enter num3: "))
smallest=num1
if num2<num1 and num2<num3:
    print(f"{num2} is smallest ")
elif num3<num1 and num3<num2:
    print(f"{num3} is smallest")
else:
    print(f"{num1} is the smallest")

#For Loop Problems:
    
#21. Write a program using a for loop to print all Armstrong numbers between 100 and 999. (Armstrong number:sum of cubes of digits equals the number itself. Example: 153 => 13+53+33 = 153).

num = int(input("Enter num: "))
for num in range(100, 1000):
    
    a = num // 100      
    b = (num // 10) % 10  
    c = num % 10        
    if a**3 + b**3 + c**3 == num:
        print(num)

#22.Write a program to generate and display the first n prime numbers using a for loop.

n = int(input(" prime numbers:"))

count = 0
num = 2

while count < n:
    is_prime = True
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print(num, end=" ")
        count += 1
    num += 1

#23.Write a program to display all numbers from 1 to 500 that are divisible by 3, but the sum of their digits should not exceed 10.

n = int(input("prime numbers:"))
for num in range(1, 501):
    if num % 3 == 0:  
        sum_digits = sum(int(digit)
    for digit in str(num))
        if sum_digits <= 10:
            print("num")
#24.Write a program using a for loop to print a pyramid of stars (*) of height n. Example for n=4:

n = int(input("Enter the height of the pyramid: "))
for i in range(n):
    for j in range(n - i - 1):
        print(" ", end="")
    for k in range(2 * i + 1):
        print("*", end="")
    print()

#25.Write a program to accept a string and check whether it is a pangram (contains all 26 alphabets at least once)
using a for loop.

s = input("Enter a string: ").lower()
alphabets = set('abcdefghijklmnopqrstuvwxyz')
if alphabets<= set(s):
    print("Pangram")
else:
    print("Not Pangram")

#27.Write a program to Check whether a number is a Harshad number.

num = int(input("Enter a number: "))
s = sum(int(d) )
for d in str(num))
if num % s == 0:
    print("Harshad Number")
else:
    print("Not Harshad")

#28.Write a program using a for loop to print all twin primes between 1 and 100. (Twin primes: pairs of prime numbers with a difference of 2, e.g., (3,5), (11,13)).
ANS : Dont know will learn about it

#29.Write a program using a for loop to display the sum of the series: 12 + 22 + 32 + ... + n2

n = int(input("Enter n: "))
total = 0

for i in range(1, n+1):
    total += i**2

print("Sum =", total)

#30.Write a program that accepts a number from the user and prints whether it is a Strong number (sum of factorials of digits = number itself) using a for loop. Example: 145 => 1! + 4! + 5! = 145.
ANS : Dont know will learn about it.

#While Loop Problems:
#31.Write a program using a while loop to find the reverse of a number and check if the reversed number is prime. Example: Input = 73 → Reverse = 37 → Prime.

num = int(input("Enter a number: "))
reverse = 0
temp = num

while temp > 0:
    reverse = reverse * 10 + temp % 10
    temp //= 10

print("Reversed:", reverse)

i = 2
prime = True
while i < reverse:
    if reverse % i == 0:
        prime = False
        break
    i += 1

if prime and reverse > 1:
    print(rev, "is prime")
else:
    print(rev, "is not prime")

#32.Write a program that continues to accept numbers from the user until the sum of digits of all numbers
entered becomes greater than 100.
num = int(input("Enter a number: "))
total = 0
while total<= 100:
    num = int(input("Enter number: "))
    total += sum(int(d)
    for d in str(num))
print("Sum of digits exceeded 100")

#33Write a program using a while loop to check whether a number is a Duck number (a number containing zero but not starting with zero, e.g., 202, 1203).

num = input("Enter a number: ")
if '0' in num[1:]:
    print("Duck Number")
else:
    print("Not a Duck Number")

#34. Write a program using a while loop to accept a number and check if it is a Happy number. (A number is happy if repeatedly replacing it with the sum of squares of its digits eventually reaches 1). Example: 19 is a happy number.
Answer : no idea will learn

#35. Write a program using a while loop to find the largest prime factor of a given number.
num = int(input("Enter number: "))
i=int
largest = 2, 1
while num>1:
    if num % i == 0:
        if largest = i:
            if num //= i:
    else:
        i += 1
print("Largest Prime Factor =", largest)

#36.Write a program to repeatedly accept a string from the user until the string entered is a palindrome.
Answer : no idea will learn

#37.Write a program using a while loop to compute the sum of digits of a number until the result becomes a single-digit number (Digital root). Example: 9875 => 9+8+7+5=29 => 2+9=11 => 1+1=2.

num = int(input("Enter a number: "))

while num >= 10:
    sumnum = 0
    n = num
    while n > 0:
       sumnum += n % 10
        n //= 10
    num = sumnum

print("Digital root:", num)

#38.Write a program using a while loop to generate the Collatz sequence for a given number. (Rule: If n is even=> n/2, if odd => 3n+1. Continue until n=1).

n = int(input("Enter a number: "))

while n != 1:
    print(n)
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1

print(n)

#39.Write a program using a while loop to accept a number and check whether it is a Kaprekar number. (Kaprekar number: if square of the number can be split into two parts whose sum equals the number. Example: 452=2025 => 20+25=45).
Answer : no idea will learn

#40.Write a program to simulate an ATM machine using a while loop where a user can:
#• Check balance
#• Deposit money
#• Withdraw money (only if balance is sufficient)
#• Exit Continue until the user chooses to exit.

balance = int(input("enter the balance:"))

while True:
    print("1.Check Balance")
    print("2.Deposit Money")
    print("3.Withdraw Money")
    print("4.Exit")

choice = int(input("Enter your choice: "))

if choice == 1:
        print("Your balance is:", balance)
elif choice == 2:
        amount = int(input("Enter amount to deposit: "))
        balance += amount
        print("New balance:", balance)
elif choice == 3:
        amount = int(input("Enter amount to withdraw: "))
        if amount <= balance:
            balance -= amount
            print("New balance:", balance)
        else:
            print("Insufficient balance")
elif choice == 4:
        print("Exit")
       
else:
        print("Invalid.")



##note ... Sir this i have done on 21st of night and the questions that i can solve have written here . the questions that i have no idea or dont have knowledge i have left it  i will learn that later today .





