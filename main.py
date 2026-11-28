expenses = []

def add_expense(category, amount):
    if amount <= 0:
        raise ValueError("Amount must be positive")
    expenses.append({"category": category, "amount": amount})

def show_summary():
    total = sum(item["amount"] for item in expenses)
    print("\nExpense summary")
    for item in expenses:
        print(f"- {item['category']}: ₹{item['amount']:.2f}")
    print(f"Total: ₹{total:.2f}")

if __name__ == "__main__":
    while True:
        category = input("Category (or 'done'): ").strip()
        if category.lower() == "done": break
        try:
            add_expense(category, float(input("Amount (₹): ")))
        except ValueError as error:
            print("Please enter a valid positive amount.", error)
    show_summary()
