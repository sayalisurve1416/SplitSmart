
from splitting import display_money


def show_history(data):
    print("\n------ EXPENSE HISTORY ------")

    if not data["expenses"]:
        print("No expense history available.")
        return

    for expense in data["expenses"]:

        print("\nExpense ID:", expense["id"])
        print("Description:", expense["description"])
        print("Category:", expense["category"])
        print("Paid by:", expense["payer"])
        print("Amount:", display_money(expense["amount"]))
        print("Date:", expense["date"])
        print("Splitting method:", expense["method"])

        print("Participants:")

        for person, share in expense["shares"].items():
            print(
                f"{person}: {display_money(share)}"
            )


def show_report(data):
    print("\n------ GROUP EXPENSE REPORT ------")

    total = sum(
        expense["amount"]
        for expense in data["expenses"]
    )

    print("Group:", data["group_name"])
    print("Members:", len(data["members"]))
    print("Total expenses:", display_money(total))
    print("Number of expenses:", len(data["expenses"]))

    category_totals = {}

    for expense in data["expenses"]:
        category = expense["category"]

        category_totals[category] = (
            category_totals.get(category, 0)
            + expense["amount"]
        )

    print("\nCategory-wise spending:")

    for category, amount in category_totals.items():
        print(category, ":", display_money(amount))
