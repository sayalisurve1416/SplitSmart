
from storage import load_data, save_data

from group import (
    create_group,
    add_member,
    show_members
)

from expense import (
    add_expense,
    delete_expense
)

from balance import show_balances

from settlement import generate_settlement

from reports import (
    show_history,
    show_report
)


def main():

    data = load_data()

    print("\n====================================")
    print("          WELCOME TO SPLITSMART")
    print("       Smart Group Expense Divider")
    print("====================================")

    while True:

        print("\n----------- MAIN MENU -----------")

        print("1. Create Expense Group")
        print("2. Add Group Members")
        print("3. View Group Members")
        print("4. Add New Expense")
        print("5. View Expense History")
        print("6. View Group Expense Report")
        print("7. Calculate Individual Balances")
        print("8. Generate Smart Settlement")
        print("9. Delete Expense")
        print("10. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            create_group(data)

        elif choice == "2":
            add_member(data)

        elif choice == "3":
            show_members(data)

        elif choice == "4":
            add_expense(data)

        elif choice == "5":
            show_history(data)

        elif choice == "6":
            show_report(data)

        elif choice == "7":
            show_balances(data)

        elif choice == "8":
            generate_settlement(data)

        elif choice == "9":
            delete_expense(data)

        elif choice == "10":
            save_data(data)

            print("\nYour data has been saved.")
            print("Thank you for using SplitSmart!")
            break

        else:
            print("Invalid choice. Please try again.")

        save_data(data)


if __name__ == "__main__":
    main()
