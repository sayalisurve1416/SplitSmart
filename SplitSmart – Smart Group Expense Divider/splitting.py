
from decimal import Decimal, InvalidOperation


def get_money(prompt):
    while True:
        try:
            amount = Decimal(input(prompt).strip())

            if not amount.is_finite() or amount <= 0:
                print("Enter an amount greater than zero.")
                continue

            paise = amount * 100

            if paise != paise.to_integral_value():
                print("Enter a maximum of 2 decimal places.")
                continue

            return int(paise)

        except InvalidOperation:
            print("Please enter a valid amount.")


def display_money(paise):
    return f"Rs. {paise / 100:.2f}"


def equal_split(total, participants):
    count = len(participants)

    if count == 0:
        raise ValueError("No participants selected.")

    base_share = total // count
    remainder = total % count

    shares = {}

    for index, person in enumerate(participants):
        shares[person] = base_share

        if index < remainder:
            shares[person] += 1

    return shares


def custom_split(total, participants):
    shares = {}

    for person in participants:
        shares[person] = get_money(
            f"Enter {person}'s share (Rs.): "
        )

    if sum(shares.values()) != total:
        print("Total shares must equal the expense amount.")
        return None

    return shares


def percentage_split(total, participants):
    percentages = {}

    for person in participants:
        while True:
            try:
                value = Decimal(
                    input(f"Enter {person}'s percentage: ")
                )

                if not value.is_finite() or value < 0:
                    print("Percentage cannot be negative.")
                    continue

                percentages[person] = value
                break

            except InvalidOperation:
                print("Enter a valid percentage.")

    if sum(percentages.values()) != Decimal("100"):
        print("Total percentage must equal 100%.")
        return None

    shares = {}
    remainders = []

    for person, percentage in percentages.items():
        exact_share = Decimal(total) * percentage / 100

        whole_paise = int(exact_share)
        shares[person] = whole_paise

        remainders.append(
            (person, exact_share - whole_paise)
        )

    remaining = total - sum(shares.values())

    remainders.sort(key=lambda item: item[1], reverse=True)

    for index in range(remaining):
        person = remainders[index][0]
        shares[person] += 1

    return shares
