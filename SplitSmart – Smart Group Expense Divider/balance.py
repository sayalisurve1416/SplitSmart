
def calculate_balances(data):
    balances = {
        member: 0 for member in data["members"]
    }

    for expense in data["expenses"]:
        payer = expense["payer"]

        balances[payer] += expense["amount"]

        for person, share in expense["shares"].items():
            balances[person] -= share

    return balances


def show_balances(data):
    balances = calculate_balances(data)

    print("\n------ INDIVIDUAL BALANCES ------")

    for person, balance in balances.items():

        amount = abs(balance) / 100

        if balance > 0:
            print(f"{person} should receive Rs. {amount:.2f}")

        elif balance < 0:
            print(f"{person} should pay Rs. {amount:.2f}")

        else:
            print(f"{person} is settled.")
