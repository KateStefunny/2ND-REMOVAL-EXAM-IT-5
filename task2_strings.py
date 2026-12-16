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



def name(first_name, last_name):

    if name(first_name):
        name = first_name.upper()

    elif name(last_name):
        name = last_name.upper()

    else:
        print("Name not in the list")

def plate(plates):
    
    if plate not in plates:
        plate = plates.strip()
    
    else:
        print("Plate not in the list")

def area(areas):
    
    if area not in areas:
        area = areas.replace()

    elif area in areas:
        are = areas.strip()

    else:
        print("Area not seen")

def slot(slots):

    if slot not in slots:
        slot = slots.title()

    elif slot in slots:
        slot = slots.upper()

    else:
        print("Slot empty")

def format_name(raw):
    parts = raw.split(",")

    last = parts[0].strip().title()
    first = parts[1].strip().title()

    return last + ", " + first


def driver_name(last, first, plate, slot):
    plate = str(plate)[-2:]
    initials = last[0].upper() + first[0].upper()
    slot = str(slot).zfill(4)

    return plate + "-" + initials + "-" + slot