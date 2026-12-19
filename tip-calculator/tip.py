def calculate_tip(bill, tip_percentage, people):
    """A function that returns the total and tip"""
    tip = bill * tip_percentage / 100
    total = bill + tip
    per_person = total / people
    return tip, total, per_person

bill = float(input("Bill amount: $ "))
tip_percentage = int(input("Tip %: "))
people = int(input("Number of people: "))

tip, total, per_person = calculate_tip(bill, tip_percentage, people)

print(f"tip: {tip}")
print(f"total: {total}")
print(f"Each person pays: ${per_person}")