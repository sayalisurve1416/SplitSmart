
from datetime import datetime

from splitting import (
    get_money,
    equal_split,
    custom_split,
    percentage_split,
    display_money
)


CATEGORIES = [
    "Food",
    "Travel",
    "Shopping",
    "Entertainment",
    "Education",
    "Other"
]


def select_member(data, message):
    members = data["members"]

    for number, name in enumerate(members, start=1):
        print(f"{number}. {name}")

    try:
        choice = int(input(message))

        if 1 <= choice <= len(members):
            return members[choice - 1]

    except ValueError:
        pass

    print("Invalid member selection.")
    return None


def select_participants(data):
    show = data["members"]

    print("\nSelect participants:")

    for number, name in enumerate(show, start=1):
        print(f"{number}. {name}")

    print("Enter numbers separated by commas.")

    try:
        choices = input("Your choices: ").split(",")
        indexes = [int(x.strip()) for x in choices]

        if not indexes:
            return None

        if len(indexes) != len(set(indexes)):
            print("Duplicate participant selection.")
            return None

        if any(i < 1 or i > len(show) for i in indexes):
            print("Invalid participant number.")
            return None

        return [show[i - 1] for i in indexes]

    except ValueError:
        print("Invalid input.")
        return None


def add_expense(data):
    if len(data["members"]) < 1:
        print("Add group members first.")
        return

    print("\n------ ADD NEW EXPENSE ------")

    description = input("Expense description: ").strip()

    if not description:
        print("Description cannot be empty.")
        return

    amount = get_money("Enter total amount (Rs.): ")

    print("\nExpense Categories:")

    for number, category in enumerate(CATEGORIES, start=1):
        print(f"{number}. {category}")

    try:
        category_choice = int(input("Select category: "))

        if not 1 <= category_choice <= len(CATEGORIES):
            print("Invalid category.")
            return

    except ValueError:
        print("Invalid category.")
        return

    category = CATEGORIES[category_choice - 1]

    print("\nWho paid?")
    payer = select_member(data, "Select payer: ")

    if payer is None:
        return

    print("\n1. Equal splitting")
    print("2. Custom amount splitting")
    print("3. Percentage splitting")
    print("4. Personal expense")

    try:
        choice = int(input("Select splitting method: "))
    except ValueError:
        print("Invalid choice.")
        return

    if choice == 4:
        participants = [payer]
        shares = {payer: amount}

    elif choice in (1, 2, 3):
        participants = select_participants(data)

        if not participants:
            return

        if choice == 1:
            shares = equal_split(amount, participants)

        elif choice == 2:
            shares = custom_split(amount, participants)

        else:
            shares = percentage_split(amount, participants)

        if shares is None:
            print("Expense was not saved.")
            return

    else:
        print("Invalid splitting method.")
        return

    expense = {
        "id": max(
    (e["id"] for e in data["expenses"]),
    default=0
) + 1,
        "description": description,
        "amount": amount,
        "category": category,
        "payer": payer,
        "participants": participants,
        "shares": shares,
        "method": choice,
        "date": datetime.now().strftime("%d-%m-%Y %H:%M")
    }

    data["expenses"].append(expense)

    print("\nExpense added successfully!")
    print("Description:", description)
    print("Total:", display_money(amount))

    for person, share in shares.items():
        print(person, "owes", display_money(share))


def delete_expense(data):
    if not data["expenses"]:
        print("No expenses available.")
        return

    print("\n------ DELETE EXPENSE ------")

    for expense in data["expenses"]:
        print(
            expense["id"],
            expense["description"],
            display_money(expense["amount"])
        )

    try:
        expense_id = int(input("Enter expense ID to delete: "))
    except ValueError:
        print("Invalid ID.")
        return

    for expense in data["expenses"]:
        if expense["id"] == expense_id:
            data["expenses"].remove(expense)
            print("Expense deleted successfully.")
            return

    print("Expense not found.")
