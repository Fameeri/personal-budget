#Simple Calculator Functions

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: cannot divide by zero!"
    return a / b

def main():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    
    print("Choose operation:")
    print("1. add")
    print("2. subtract")
    print("3. multiply")
    print("4. divide")
    choice = input("enter choice (1-4): ")
    
    print()
    
    if choice == "1":
        result = add(a, b)
        print(f"{a} + {b} = {result}")
    elif choice == "2":
        result = subtract(a, b)
        print(f"{a} - {b} = {result}")
    elif choice == "3":
        result = multiply(a, b)
        print(f"{a} * {b} = {result}")
    elif choice == "4":
        result = divide(a, b)
        if isinstance(result, str):
            print(result)
        else:
            print(f"{a} / {b} = {result}")
    else:
        print("invalid choice.")
        
main()
    