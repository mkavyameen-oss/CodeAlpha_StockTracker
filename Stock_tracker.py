
stocks = {}

while True:
    print("\n--- Stock Portfolio Tracker ---")
    print("1. Add Stock")
    print("2. View Portfolio")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter stock name: ")
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price: "))

        stocks[name] = quantity * price
        print("Stock added successfully!")

    elif choice == "2":
        total = 0
        print("\nYour Portfolio:")

        for name, value in stocks.items():
            print(name, ":", value)
            total += value

        print("Total Investment:", total)

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
