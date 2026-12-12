#Question - 1
'''Write a program that takes salary as input. Using conditional statements,
calculate the final tax rate based on these rules:
• If salary < 30,000 → 5%
• If salary is 30,000–70,000 → 15%
• If salary > 70,000 → 25%

salary=float(input("Enter the Salary :: "))
if(salary<30000):
    tax=salary*0.05
elif(salary>=30000 and salary<=70000):
    tax=salary*0.15     
else:
    tax=salary*0.25
print("Final Tax Amount :: ",tax)
print("Final Salary after Tax :: ",salary-tax)'''

#Question - 2
'''Write a function that takes two integers "a" and "b" and prints all even
numbers between them (inclusive).

def print_even_numbers(a, b):
    for num in range(a, b + 1):
        if num % 2 == 0:
            print(num)

a=int(input("Enter the first integer (a): "))
b=int(input("Enter the second integer (b): "))
print_even_numbers(a, b)'''

#Question - 3
'''Write a function that prints the digits of a number, " n ".
For eg: n = 312, there are 3 digits in it 3, 1 and 2 & we need to print them.

[Hint - The right most digit of a number N is N%10.
And to remove the right most digit from a number, we can do N = N / 10.]

def print_digits(n):
    if n == 0:
        print(0)
    else:
        while n > 0:
            digit = n % 10
            print(digit)
            n //= 10

n = int(input("Enter a number: "))
print("-----The digits of the number are----")
print_digits(n)'''

#Question - 4
'''Write a function to return the count of the number of digits in a number, n.

def count_digits(n):
    if n == 0:
        return 1
    count = 0
    while n > 0:
        count += 1
        n //= 10
    return count

n = int(input("Enter a number: "))
print("The number of digits in the number is:", count_digits(n))'''

#Question - 5
'''Write a function to return the sum of the digits of a number, n.
def sum_of_digits(n):
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total

n = int(input("Enter a number: "))
print("The sum of the digits in the number is:", sum_of_digits(n))'''

#Question - 6
'''Write a program to print all numbers from 1 to 100 that are divisible by both 3
and 5.

for i in range(1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print(i)'''

#Question - 7
'''Design a program to continuously input a number from user & print if it is
positive or negative until the user enters “Quit”.

while True:
    user_input = input("Enter a number (or 'Quit' to exit): ")
    if user_input == "Quit":
        break
    number = float(user_input)
    if number > 0:
        print("The number is positive.")
    elif number < 0:
        print("The number is negative.")
    else:
        print("The number is zero.")'''

#Question - 8
'''Letʼs create a Simple Calculator that performs arithmetic operations. Create
a function calculator(a, b, operation) that performs addition, subtraction,
multiplication, or division based on the operation parameter.
[ operation parameter can have values '+', '-', '*', and '/' ]
def calculator(a, b, operation):
    if operation == '+':
        return a + b    
    elif operation == '-':
        return a - b
    elif operation == '*':
        return a * b
    elif operation == '/':
        if b != 0:
            return a / b
        else:
            return "Error: Division by zero"
    else:
        return "Error: Invalid operation"

a = float(input("Enter the first number (a): "))
b = float(input("Enter the second number (b): "))
operation = input("Enter the operation (+, -, *, /): ")
result = calculator(a, b, operation)
print("The result is:", result)'''

#Question - 9
'''Write a function is_prime(n) that returns True if n is a prime number and False otherwise, using a loop.
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n-1):
        if n % i == 0:
            return False
    return True

n = int(input("Enter a number: "))
print("Is the number prime ?\n=>", is_prime(n))'''

#Question - 10
'''Letʼs create a “Number Guessing Game”. Given a secret number (already
decided by you), write a program that asks the user to guess it and prints:

• "Too high" if the guess is above the number
• "Too low" if the guess is below the number
• "Correct!" if the guess matches the secret number'''

secret_number = 42  # You can change this to any number you like
while True:
    guess = int(input("Guess the secret number: "))
    if guess > secret_number:
        print("Too high")       
    elif guess < secret_number:
        print("Too low")
    else:
        print("Correct!")
        break

