# Task 5 - Put it all together (15 points)
#
# Create an exit receipt for one driver. Use your work from Tasks 2 to 4.
# Keep the seven input lines. Quotes in the example only show spaces.
#
# Example input, one value per line
# "  jessa "
# " FLORES "
# " klt-4815 "
# PHP 32.50
# 125
# student
# 100
#
# Expected output
# Driver: Jessa Flores
# Plate: KLT4815
# Duration: 2h 5m
# Hours billed: 3
# Parking fee: 97.50
# Discount: 19.50
# Amount due: 78.00
# Paid: 100.00
# Change: 22.00
#
# 1. Format the driver's name and plate as in Task 2. Omit the location
#    and ticket code on this receipt.
# 2. Show the actual duration and compute the fee for all hours started
#    using Task 3. Every stay lasts at least one minute.
# 3. Apply the permit discount and the 40-peso limit from Task 4.
# 4. Print the amount due and the actual payment, even for a short payment.
# 5. If payment covers the amount due, print the change. Exact payment
#    gives "Change: 0.00". Otherwise, print the amount still owed as the
#    last line. For a payment of 75 in the example, the last two lines are
#    Paid: 75.00
#    Balance due: 3.00
#
# Round each money calculation to two decimals and display money with
# exactly two decimals. Keep input() free of prompts. Print nine lines.

first_name = input()
last_name = input()
plate = input()
rate_text = input()
minutes = int(input())
permit = input()
payment = float(input())

first_name = input().strip().title()
last_name = input().strip().title()
plate = input().strip().replace(" ", "").replace("-", "").upper()
area = input().strip().title()
slot = input().strip().upper()

ticket = first_name[0] + last_name[0] + "-" + plate[-3:]

print("Driver:", first_name, last_name)
print("Plate:", plate)
print("Location:", area, "/", slot)
print("Ticket:", ticket)


rate_text = input()
minutes = int(input())
payment = float(input())

rate = float(rate_text.replace("PHP", "").strip())

hours = minutes // 60
leftover_minutes = minutes % 60

billed_hours = (minutes + 59) // 60

fee = round(rate * billed_hours, 2)
change = round(payment - fee, 2)

print(f"Duration: {hours}h {leftover_minutes}m")
print(f"Hours billed: {billed_hours}")
print(f"Parking fee: {fee:.2f}")
print(f"Paid: {payment:.2f}")
print(f"Change: {change:.2f}")

permit = input().strip().lower()
parking_fee = float(input())
payment = float(input())

if permit == "student":
    rate = 0.20
elif permit == "faculty" or permit == "staff":
    rate = 0.30
else:
    rate = 0.0

discount = parking_fee * rate
if discount > 40:
    discount = 40.0

discount = round(discount, 2)
amount_due = round(parking_fee - discount, 2)

print(f"Discount: {discount:.2f}")
print(f"Amount due: {amount_due:.2f}")

if payment >= amount_due:
    print("Payment OK")
else:
    print("Insufficient payment")
