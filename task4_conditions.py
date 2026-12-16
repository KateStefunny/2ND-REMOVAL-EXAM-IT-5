# Task 4 - Conditions (25 points)
#
# The parking office offers a discount to drivers with a campus permit.
# Keep the three input lines. The parking fee is already calculated.
# Ignore capitalization and surrounding spaces in the permit type.
#
#   student          -> 20% off the parking fee
#   faculty or staff -> 30% off the parking fee
#   any other type   -> no discount
#
# The maximum discount is 40 pesos per stay. For example, if the computed
# discount is 54 pesos, deduct only 40 pesos from the parking fee.
#
# Example input
# faculty
# 180
# 140
#
# Expected output
# Discount: 40.00
# Amount due: 140.00
# Payment OK
#
# 1. Use if / elif / else to select the percentage. Apply the limit of
#    40 pesos, then round the discount to two decimal places.
# 2. Subtract the discount from the parking fee and round to two decimals.
#    Display both money amounts with exactly two decimal places.
# 3. Print "Payment OK" if the driver pays the exact amount or more.
#    Otherwise, print "Insufficient payment".
#
# Use input() without prompts. Print exactly three lines.

permit = input()
parking_fee = float(input())
payment = float(input())

# TODO - Write your code below.



permit = input()
parking_fee = float(input())
payment = float(input())



while True:
    command = input().strip()

    if command == "":
        continue

    parts = command.split(maxsplit=2)
    action = parts[0].upper()

    if action == "Name":
        print("Driver name")
        break

    elif action == "Area":
        if len(parts) < 3:
            print("Missing Area")
            continue

        payment = parts[1].upper()
        name = " ".join(parts[2].split()).title()

        if payment not in pay:
            payment[pay] = []

        if name in payment[pay]:
            print("Already Paid:", name)

        elif len(payment[pay]) >= 3:
            print("Payment", payment, "is full")

        else:
            payment[pay].append(name)
            payment[pay].sort()
            print("Slot:", name, "in", payment)

    elif action == "slot":
        if len(parts) < 3:
            print("Missing Slot")
            continue

        payment = parts[1].upper()
        name = " ".join(parts[2].split()).title()

        if payment in pay and name in payment[pay]:
            sections[section].remove(name)
            print("Plate:", name, "from", payment)
        else:
            print("Not found:", name, "in", payment)

    elif action == "palte":
        if len(parts) < 2:
            print("Missing plate")
            continue

        payment = parts[1].upper()

        if payment not in pay:
            payment[pay] = []

        if len(payment[pay]) == 0:
            print(payment + " (0/3): empty")
        else:
            print(payment + " (" + str(len(payment[pay])) + "/3): " + ", ".join(payment[pay]))

    elif action == "COUNT":
        total = 0

        for payment in pay:
            total += len(payment[pay])

        print("Total payment:", total)

    else:
        print("Unknown command:", action)
