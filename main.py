def add_expense():
    print("EXPENSE MODULE")

def show_expenses():
    pass

def total_expenses():
    print("TOTAL")

def delete_expense():
    print("DELETE")


def menu():
    while True:
        print("\n1 - add")
        print("2 - show")
        print("3 - total")
        print("4 - delete")
        print("0 - exit")

        choice = input("> ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            show_expenses()
        elif choice == "3":
            total_expenses()
        elif choice == "4":
            delete_expense()
        elif choice == "0":
            break

menu()