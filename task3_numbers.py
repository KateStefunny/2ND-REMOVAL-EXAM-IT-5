# Task 3 - Numbers (15 points)
#
# The cashier charges for every hour or part of an hour. A 60-minute stay
# costs one hour. A 61-minute stay costs two hours. No discounts apply yet.
#
# Keep the three input lines. The hourly rate starts with PHP, with or
# without a space before the amount, as in PHP 32.50 or PHP20. The stay
# is a positive whole number of minutes. The payment is sufficient.
#
# Example input
# PHP 32.50
# 125
# 100
#
# Expected output
# Duration: 2h 5m
# Hours billed: 3
# Parking fee: 97.50
# Paid: 100.00
# Change: 2.50
#
# 1. Remove PHP and convert the hourly rate to a number.
# 2. Use // and % to express the actual duration as whole hours and
#    leftover minutes. Print both values, even if one of them is zero.
# 3. Round the time UP to a whole number of hours for billing. Do not
#    add another hour when the duration is already an exact hour.
# 4. The parking fee is the hourly rate times the hours billed.
#    Subtract this fee from the payment to get the change.
# 5. Round monetary calculations to two decimals using round(value, 2).
#    Show money with exactly two decimal places, without PHP.
#
# Use input() without prompts. Print exactly five lines.

rate_text = input()
minutes = int(input())
payment = float(input())

# TODO - Write your code below.
rate_text = input()
minutes = int(input())
payment = float(input())

# 1. Remove PHP and convert the hourly rate to a number
rate = float(rate_text.replace("PHP", "").strip())

# 2. Express actual duration as whole hours and leftover minutes
hours = minutes // 60
leftover_minutes = minutes % 60

# 3. Round the time UP to a whole number of hours for billing
hours_billed = (minutes + 59) // 60

# 4 & 5. Calculate fee and change, rounded to two decimals
parking_fee = round(rate * hours_billed, 2)
change = round(payment - parking_fee, 2)

# Output the five lines formatted as requested
print(f"Duration: {hours}h {leftover_minutes}m")
print(f"Hours billed: {hours_billed}")
print(f"Parking fee: {parking_fee:.2f}")
print(f"Paid: {payment:.2f}")
print(f"Change: {change:.2f}")

