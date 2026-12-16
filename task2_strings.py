# Task 2 - Strings (15 points)
#
# Create a parking ticket for a driver entering the campus. Keep the five
# input lines below. Quotation marks in examples only show spaces.
#
# Example input, one value per line
# "  jessa "       first name
# " FLORES "       last name
# " klt-4815 "     license plate
# " north lot "    parking area
# " b07 "          slot
#
# Expected output
# Driver: Jessa Flores
# Plate: KLT4815
# Location: North Lot / B07
# Ticket: JF-815
#
# 1. Remove surrounding spaces from all five entries. Use title case for
#    the names and parking area. Use uppercase for the slot.
# 2. Remove all spaces and hyphens from the plate. Convert its letters
#    to uppercase. Each plate ends in at least three digits.
# 3. Build the ticket code from the uppercase initials of the first
#    name and surname, a hyphen and the last three digits of the plate.
#    Keep leading zeros. For a compound surname use its first letter.
#
# Hints: strip(), title(), upper(), replace(), indexing and slicing.
# Use input() without prompts. Print exactly four lines.

first_name = input()
last_name = input()
plate = input()
area = input()
slot = input()

# TODO - Write your code below.
first_name = input()
last_name = input()
plate = input()
area = input()
slot = input()

# TODO - Write your code below.
# 1. Clean and format names, area, and slot
clean_first = first_name.strip().title()
clean_last = last_name.strip().title()
clean_area = area.strip().title()
clean_slot = slot.strip().upper()

# 2. Clean and format license plate
clean_plate = plate.strip().replace(" ", "").replace("-", "").upper()

# 3. Build the ticket code
initials = clean_first[0] + clean_last[0]
last_three_digits = clean_plate[-3:]
ticket_code = f"{initials}-{last_three_digits}"

# Output the exact four lines
print(f"Driver: {clean_first} {clean_last}")
print(f"Plate: {clean_plate}")
print(f"Location: {clean_area} / {clean_slot}")
print(f"Ticket: {ticket_code}")

