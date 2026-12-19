# Name: Himesh Kumar Thakur
# Roll Number: RU-25-10592
# Unit: 1
# Question Number: 1.1

import math

def get_number(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid integer.")

def prime_check(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def prime_factors(n):
    factors, divisor = [], 2
    while n > 1:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    return factors

def is_armstrong(n):
    digits = str(abs(n))
    return n >= 0 and sum(int(d) ** len(digits) for d in digits) == n

def is_palindrome(n):
    return str(n) == str(n)[::-1]

def show_pyramid(rows):
    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

while True:
    print("\\n1. Prime check and factors")
    print("2. Armstrong and palindrome")
    print("3. GCD and LCM")
    print("4. Numeric pyramid")
    print("5. Future option")
    print("0. Exit")
    choice = input("Choose an option: ").strip()

    if choice == "0":
        print("Program ended.")
        break
    elif choice == "1":
        n = get_number("Enter a positive integer: ")
        if n <= 0:
            print("Enter a number greater than zero.")
            continue
        print("Prime:", "Yes" if prime_check(n) else "No")
        print("Prime factors:", prime_factors(n))
    elif choice == "2":
        n = get_number("Enter a non-negative integer: ")
        print("Armstrong:", "Yes" if is_armstrong(n) else "No")
        print("Palindrome:", "Yes" if is_palindrome(n) else "No")
    elif choice == "3":
        a, b = get_number("First number: "), get_number("Second number: ")
        gcd = math.gcd(a, b)
        lcm = abs(a * b) // gcd if gcd else 0
        print("GCD:", gcd, "LCM:", lcm)
    elif choice == "4":
        rows = get_number("Number of rows (1-20): ")
        if 1 <= rows <= 20:
            show_pyramid(rows)
        else:
            print("Rows must be between 1 and 20.")
    elif choice == "5":
        pass
        print("This option is reserved for a future feature.")
    else:
        print("Invalid choice.")
        continue
