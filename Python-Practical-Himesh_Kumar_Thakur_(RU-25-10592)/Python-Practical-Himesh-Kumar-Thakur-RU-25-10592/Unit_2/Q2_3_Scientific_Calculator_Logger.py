# Name: Himesh Kumar Thakur
# Roll Number: RU-25-10592
# Unit: 2
# Question Number: 2.3

import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""

history = []

def calculate():
    print("\\n1 Add  2 Subtract  3 Multiply  4 Divide")
    print("5 Power  6 Square root  7 Log  8 Sin (degrees)  0 Exit")
    choice = input("Select: ").strip()
    if choice == "0":
        return False
    try:
        if choice in {"1", "2", "3", "4", "5"}:
            a = float(input("First number: "))
            b = float(input("Second number: "))
            if choice == "1": result, expression = a + b, f"{a} + {b}"
            elif choice == "2": result, expression = a - b, f"{a} - {b}"
            elif choice == "3": result, expression = a * b, f"{a} * {b}"
            elif choice == "4": result, expression = a / b, f"{a} / {b}"
            else: result, expression = a ** b, f"{a} ** {b}"
        elif choice == "6":
            a = float(input("Number: "))
            if a < 0: raise NegativeSqrtError("Cannot calculate square root of a negative number.")
            result, expression = math.sqrt(a), f"sqrt({a})"
        elif choice == "7":
            a = float(input("Number (greater than 0): "))
            result, expression = math.log(a), f"log({a})"
        elif choice == "8":
            a = float(input("Angle in degrees: "))
            result, expression = math.sin(math.radians(a)), f"sin({a} degrees)"
        else:
            print("Invalid menu choice.")
            return True
        if not math.isfinite(result):
            raise OverflowError("Result is too large or not finite.")
    except ZeroDivisionError:
        print("Error: division by zero.")
    except NegativeSqrtError as error:
        print("Error:", error)
    except (ValueError, OverflowError) as error:
        print("Input/calculation error:", error)
    except Exception as error:
        print("Unexpected error:", error)
    else:
        print("Result:", result)
        history.append({"calculation": expression, "result": result})
    finally:
        print("Audit: calculation attempt completed.")

    return True

while calculate():
    pass

print("\\nValid calculation history:")
for item in history:
    print(item["calculation"], "=", item["result"])
