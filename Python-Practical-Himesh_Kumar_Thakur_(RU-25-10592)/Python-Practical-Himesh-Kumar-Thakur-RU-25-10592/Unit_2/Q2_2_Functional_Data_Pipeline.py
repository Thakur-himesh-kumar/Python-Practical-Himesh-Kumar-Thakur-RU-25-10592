# Name: Himesh Kumar Thakur
# Roll Number: RU-25-10592
# Unit: 2
# Question Number: 2.2

operations = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def greet(name="Student"):
    return f"Hello, {name}!"

def describe_person(name, course):
    return f"{name} studies {course}."

def track_operation():
    global operations
    operations += 1
    return operations

def main():
    global operations
    while True:
        print("\\n1 Fibonacci  2 Factorial  3 Recursive list sum")
        print("4 Binary search  5 Function arguments/scope  6 Data pipeline  0 Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "0":
                break
            elif choice == "1":
                n = int(input("n (0-20): "))
                if not 0 <= n <= 20: raise ValueError
                print("Fibonacci:", [fibonacci(i) for i in range(n)])
            elif choice == "2":
                n = int(input("n (0-20): "))
                if not 0 <= n <= 20: raise ValueError
                print("Factorial:", factorial(n))
            elif choice == "3":
                values = list(map(int, input("Enter integers separated by spaces: ").split()))
                print("Sum:", recursive_sum(values))
            elif choice == "4":
                values = sorted(map(int, input("Enter integers separated by spaces: ").split()))
                target = int(input("Target: "))
                print("Sorted list:", values, "Index:", binary_search(values, target))
            elif choice == "5":
                name = input("Name (blank for default): ").strip()
                print(greet(name) if name else greet())
                print(describe_person(course="Cybersecurity", name="Anshu"))
                print("Operations tracked:", track_operation())
            elif choice == "6":
                values = list(map(float, input("Enter numbers separated by spaces: ").split()))
                clean = list(filter(lambda x: x >= 0, values))
                evens = list(filter(lambda x: x % 2 == 0, clean))
                transformed = list(map(lambda x: round(x * 0.9, 2), evens))
                squared = list(map(lambda x: round(x ** 2, 2), transformed))
                print("Cleaned:", clean, "Evens:", evens)
                print("10% discounted:", transformed, "Squared:", squared)
            else:
                print("Invalid choice.")
                continue
            operations += 1
        except ValueError:
            print("Invalid input. Please enter valid numbers.")
    print("Total operations executed:", operations)

if __name__ == "__main__":
    main()
