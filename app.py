
from flask import Flask, render_template, request, redirect
import json

app = Flask(__name__)


# Load expenses from JSON file
def load_expenses():
    try:
        with open("expenses.json", "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


# Save expenses to JSON file
def save_expenses(expenses):
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)


# Dashboard page
@app.route("/")
def home():
    expenses = load_expenses()

    selected_category = request.args.get("category", "")

    if selected_category:
        filtered_expenses = [
            expense for expense in expenses
            if expense["category"].lower() == selected_category.lower()
        ]
    else:
        filtered_expenses = expenses

    total_expenses = sum(
        expense["amount"] for expense in filtered_expenses
    )

    categories = sorted(set(
        expense["category"] for expense in expenses
    ))
    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount
            
    return render_template(
    "index.html",
    expenses=filtered_expenses,
    total_expenses=total_expenses,
    categories=categories,
    selected_category=selected_category,
    category_totals=category_totals
)

# Add a new expense
@app.route("/add_expense", methods=["POST"])
def add_expense():
    expenses = load_expenses()

    name = request.form.get("name", "").strip()
    amount = request.form.get("amount", "")
    category = request.form.get("category", "").strip()

    if not name or not category or not amount:
        return redirect("/")

    try:
        amount = float(amount.replace(",", "."))
    except ValueError:
        return redirect("/")

    if amount <= 0:
        return redirect("/")

    expense = {
        "name": name,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    save_expenses(expenses)

    return redirect("/")

# Delete an expense
@app.route("/delete_expense/<int:expense_index>", methods=["POST"])
def delete_expense(expense_index):
    expenses = load_expenses()

    if 0 <= expense_index < len(expenses):
        expenses.pop(expense_index)
        save_expenses(expenses)

    return redirect("/")

# Edit an expense
@app.route("/edit_expense/<int:expense_index>", methods=["GET", "POST"])
def edit_expense(expense_index):
    expenses = load_expenses()

    if expense_index < 0 or expense_index >= len(expenses):
        return redirect("/")

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        amount = request.form.get("amount", "")
        category = request.form.get("category", "").strip()

        if not name or not amount or not category:
            return redirect("/")

        try:
            amount = float(amount.replace(",", "."))
        except ValueError:
            return redirect("/")

        if amount <= 0:
            return redirect("/")

        expenses[expense_index] = {
            "name": name,
            "amount": amount,
            "category": category
        }

        save_expenses(expenses)
        return redirect("/")

    expense = expenses[expense_index]

    return render_template(
        "edit_expense.html",
        expense=expense,
        expense_index=expense_index
    )

if __name__ == "__main__":
 app.run(debug=True, port=5001)