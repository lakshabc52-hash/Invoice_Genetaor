def generate_invoice():
    print("\n====== INVOICE GENERATOR ======\n")

    customer_name = input("Enter customer name: ")
    date = input("Enter date (YYYY-MM-DD): ")

    items = []
    total_amount = 0

    while True:
        item_name = input("\nEnter item name: ")
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price per item: "))

        total = quantity * price
        total_amount += total

        items.append((item_name, quantity, price, total))

        more = input("Add another item? (y/n): ").lower()
        if more != 'y':
            break

    # Print Invoice
    print("\n\n========== INVOICE ==========")
    print(f"Customer Name: {customer_name}")
    print(f"Date: {date}")
    print("-----------------------------------")
    print("{:<15} {:<10} {:<10} {:<10}".format("Item", "Qty", "Price", "Total"))

    for item in items:
        print("{:<15} {:<10} {:<10} {:<10}".format(item[0], item[1], item[2], item[3]))

    print("-----------------------------------")
    print(f"Grand Total: ₹{total_amount}")
    print("===================================\n")


# Run program
generate_invoice()