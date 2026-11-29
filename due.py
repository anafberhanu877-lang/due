def calculate_due_amount(total_bill, amount_paid):
    return amount_paid - total_bill


# Given values from the story
bill = 2.50
paid = 4.00

# Calculate the change to be returned
change = calculate_due_amount(bill, paid)

print(f"Total bill: ${bill:.2f}")
print(f"Amount paid: ${paid:.2f}")
print(f"Amount the shopkeeper should return: ${change:.2f}")