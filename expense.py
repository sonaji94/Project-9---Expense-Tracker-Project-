# Expense Tracker Project

expensesList = []

print("Welcome to Expense Tracker:")

while True:
    print("\n==== MENU ====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Kharcha")
    print("4. Exit")

    choice = int(input("Please Enter Your Choice: "))

    # 1. ADD EXPENSE
    if choice == 1:
        date = input("Kis date par kharcha kiya tha?: ")
        category = input(
            "Kis type ka kharcha kiya? (Food, Travel, Makeup, Books): "
        )
        description = input("Aur detail dedo: ")
        amount = float(input("Enter the amount: "))

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expensesList.append(expense)

        print("\nDONE bro. Expense is added successfully")

    # 2. VIEW ALL EXPENSES
    elif choice == 2:
        if len(expensesList) == 0:
            print("No Expenses Added. Jao pehle kharcha karo.")

        else:
            print("\n===== Ye hai aapka sara expense =====")

            count = 1

            for eachKharcha in expensesList:
                print(
                    f"Kharcha Number {count} -> "
                    f"{eachKharcha['date']}, "
                    f"{eachKharcha['category']}, "
                    f"{eachKharcha['description']}, "
                    f"{eachKharcha['amount']}"
                )

                count = count + 1

    # 3. VIEW TOTAL SPENDING
    elif choice == 3:
        total = 0

        for eachKharcha in expensesList:
            total = total + eachKharcha["amount"]

        print("\nTOTAL KHARCHA =", total)

    # 4. EXIT
    elif choice == 4:
        print("Dhanyawad aapne humara system use kiya 😄")
        break

    else:
        print("INVALID CHOICE. TRY AGAIN")