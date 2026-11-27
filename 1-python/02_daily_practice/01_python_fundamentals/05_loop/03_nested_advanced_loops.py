# Project: Supplier Delivery Verification System
# Client Request A small retail company receives deliveries from several suppliers every morning.
# Staff must verify that the products delivered match the products on the company's purchase orders.
import filecmp

# Currently, employees check the paperwork manually.
# This is time-consuming, and missing products or unexpected deliveries sometimes go unnoticed.

# The operations manager wants a Python utility that compares the expected deliveries with the received stock,
# identifies discrepancies, and produces a report for follow-up with suppliers.

# Data Source
# The records are realistic sample purchase-order and delivery data supplied for this client scenario.

# Business Rules
# - A delivery is complete when the received quantity equals the expected quantity.
# - A delivery is short when the received quantity is greater than zero but less than the expected quantity.
# - An expected product with a received quantity of zero is considered not delivered.
# - A received product that does not appear on that supplier's expected order is an unexpected delivery.
# - Products must be matched using both the supplier and product name. The same product supplied by different suppliers must be evaluated independently.
# - Every expected product must receive a delivery status, including products that have no corresponding received record.
# - Unexpected deliveries must be reported separately and must not be mistaken for fulfillment of another supplier's order.
# - The report must identify suppliers with discrepancies and explain the relevant product and quantity.
# - The program must distinguish between a supplier that has no discrepancies and one whose delivery records could not be matched.
# - If there are no received records, the report must still accurately identify the expected products that remain undelivered.

# Testing expectations
# Verify that the program correctly handles:
# - A product delivered in exactly the expected quantity.
# - A product delivered in a smaller positive quantity.
# - An expected product with a received quantity of zero.
# - A product that appears only in the received records.
# - The same product ordered from two different suppliers.
# - A supplier with no received records.
# - An empty received-delivery dataset.
# - Totals that reconcile with the original records.

#BEGIN
expected = []
received = []
expected_lines_count = 0
complete = 0
short = 0
missing = 0
unexpected = 0

first_file = "expected_delivery.txt"
with open(first_file) as file:
    for line in file:
        line = line.strip()
        supplier, product, quantity = line.split(",")
        expected.append((supplier, product, int(quantity)))
























f = open("received.txt")


for line in f:
    line = line.strip()
    supplier, product, quantity = line.split(",")
    received.append((supplier, product, int(quantity)))

f.close()



for supplier, product, quantity in expected:
    found = False
    qty = 0

    for s, p, q in received:
        if supplier == s and product == p:
            found = True
            qty = q

    if qty == quantity:
        status = "Complete"
        complete = complete + 1
    elif qty > 0 and qty < quantity:
        status = "Short Delivery"
        short = short + 1
    else:
        status = "Not Delivered"
        missing = missing + 1

    print(supplier, product, quantity, qty, status)

for s, p, q in received:
    found = False

    for supplier, product, quantity in expected:
        if s == supplier and p == product:
            found = True

    if not found:
        print(s, p, q, "Unexpected")
        unexpected = unexpected + 1

print("Expected:", len(expected))
print("Complete:", complete)
print("Short:", short)
print("Not Delivered:", missing)
print("Unexpected:", unexpected)