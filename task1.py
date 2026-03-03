def print_menu():
    print("1. Factorial")
    print("2. Even numbers till N")
    print("3. Divide two numbers")
    print("4. View History")
    print("5. Exit")

def save_single_entry(entry):
    with open("history.txt", "a") as file:
        file.write(entry + "\n")

def factorial(n):
    if n < 0:
        return "Factorial not defined for negative numbers"
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

def even_numbers(n):
    return list(range(2, n + 1, 2))

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero!"
    
def view_history():
    try:
        with open("history.txt", "r") as file:
            history = file.readlines()
            if history:
                print("History:")
                for entry in history:
                    print(entry.strip())
            else:
                print("No history found.")
    except FileNotFoundError:
        print("No history found.")

def main():
    while True:
        print_menu()
        choice = input("Enter your choice: ")
        
        if choice == '1':
            try:
                n = int(input("Enter a number: "))
            except ValueError:
                print("Please enter a valid integer!")
                continue
            result = factorial(n)
            entry = f"Factorial of {n} is {result}"
            print(entry)
            save_single_entry(entry)
        elif choice == '2':
            try:
                n = int(input("Enter a number: "))
            except ValueError:
                print("Please enter a valid integer!")
                continue
            print(f"Even numbers till {n}:")
            evens = even_numbers(n)
            print(evens)
            save_single_entry(f"Even numbers till {n}")
        elif choice == '3':
            try:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
            except ValueError:
                print("Please enter valid numbers!")
                continue
            result = divide(a, b)
            print(result)
            save_single_entry(f"Divide {a} by {b} = {result}")
        elif choice == '4':
            view_history()
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

main()