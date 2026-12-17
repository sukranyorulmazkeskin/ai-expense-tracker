import json

# Function to load expenses from the JSON file
def load_expenses():
    try:
        with open("expenses.json", "r") as file:
            expenses = json.load(file)
            return expenses

    except (FileNotFoundError, json.JSONDecodeError):
        return []
   
expenses = load_expenses()

# Function to save expenses to the JSON file
def save_expenses():
    with open("expenses.json", "w") as file:
        json.dump(expenses, file)

# Function to add an expense
def add_expense(name, amount, category):
    expense = {
        "name": name,
        "amount": amount,
        "category": category
    }
    expenses.append(expense)
    save_expenses()
    print("Expense added successfully!")

#Function to view all expenses
def view_expenses():
    if not expenses:
        print("No expenses found.")
    else:
        for expense in expenses:
            print("Name:", expense["name"])
            print("Amount:", expense["amount"])
            print("Category:", expense["category"])
            print("------------------------")

#Function to view total expenses
def calculate_total_expenses():
    total = sum(expense["amount"] for expense in expenses)
    return total

#Function to filter expenses by category
def filter_by_category(category):
    category_filter = category.strip().lower()

    filtered_expenses = [
        expense for expense in expenses
        if expense["category"].strip().lower() == category_filter
    ]

    if not filtered_expenses:
        print(f"No expenses found in category '{category_filter}'.")
    else:
        print(f"Expenses in category '{category_filter}':")
        total = sum(expense["amount"] for expense in filtered_expenses)
        print("Total Expenses in category:", total)

        for expense in filtered_expenses:
            print("Name:", expense["name"])
            print("Amount:", expense["amount"])
            print("Category:", expense["category"])
            print("------------------------")

#Function to view all categories
def view_categories():
   if not expenses:
    print("No expenses found.")
   else:
    categories = set(expense["category"] for expense in expenses)
    print("Categories:")
    for category in categories:
            print("-", category)

while True:

    # Title of this project
  print("================================")
  print("EXPENSE TRACKER")
  print("================================")

# Subtitles of this project
  print("1. Add Expense")
  print("2. View All Expenses")
  print("3. View Total Expenses")
  print("4. Filter by Category")
  print("5. View Categories")
  print("6. Exit")

# Get selection from user
  choice = int(input("Please select an option (1-6): "))

#Check which option the user selected
  if choice == 1:
    print("ADD EXPENSE SELECTED")
    add_expense(input("Enter expense name: "), float(input("Enter expense amount: ").replace(",", ".")), input("Enter expense category: "))

  elif choice == 2:
    print("VIEW ALL EXPENSES SELECTED")
    view_expenses()

  elif choice == 3:
    print("VIEW TOTAL EXPENSES SELECTED")
    calculate_total_expenses()
    print("Total Expenses: ", calculate_total_expenses())

  elif choice == 4:
    print("FILTER BY CATEGORY SELECTED")
    filter_by_category(input("Enter category to filter by: "))

  elif choice == 5:
    print("VIEW CATEGORIES SELECTED")
    view_categories()

  elif choice == 6:
      print("Exit selected")
      break
  else:
      print("Invalid option. Please select a valid option (1-6).")

