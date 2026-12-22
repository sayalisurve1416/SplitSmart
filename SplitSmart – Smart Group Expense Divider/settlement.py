
from balance import calculate_balances
from splitting import display_money


def generate_settlement(data):
    balances = calculate_balances(data)

    creditors = []
    debtors = []

    for person, balance in balances.items():

        if balance > 0:
            creditors.append([person, balance])

        elif balance < 0:
            debtors.append([person, -balance])

    print("\n------ SMART SETTLEMENT ------")

    if not creditors and not debtors:
        print("Everyone is settled!")
        return

    transactions = []

    i = 0
    j = 0

    while i < len(debtors) and j < len(creditors):

        debtor = debtors[i]
        creditor = creditors[j]

        payment = min(debtor[1], creditor[1])

        transactions.append(
            (debtor[0], creditor[0], payment)
        )

        debtor[1] -= payment
        creditor[1] -= payment

        if debtor[1] == 0:
            i += 1

        if creditor[1] == 0:
            j += 1

    for sender, receiver, amount in transactions:
        print(
            f"{sender} pays {receiver}: "
            f"{display_money(amount)}"
        )

    print("\nTotal transactions:", len(transactions))
