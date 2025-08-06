
def calculate_budget():
    income = float(input("Enter your monthly income: $"))
    rent = float(input("Enter rent expense: $"))
    food = float(input("Enter food expenses: $"))
    travel = float(input("Enter travel expense: $"))
    
    total_expense = rent + food + travel
    remaining = income - total_expense
    
    print("\n=== Budget Summary ===")
    print(f"Monthly income: ${income:.2f}")
    print(f"Total expenses: ${total_expense:.2f}")
    print(f"Remaining money: ${remaining:.2f}")
    
    print("Budget Advice:", end= " ")
    if remaining < 0:
        print("Your overspending! Cut back on expenses.")
    elif remaining < 100:
        print("Your budget is tight. Be careful with spending.")
    else:
        print("Great job! you have money left over.")
#Call the function        
calculate_budget()