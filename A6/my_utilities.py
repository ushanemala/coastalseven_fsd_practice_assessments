def get_interest_details():
    principal = float(input("Enter principal amount: "))
    rate = float(input("Enter interest rate: "))
    time = float(input("Enter time in years: "))
    return principal, rate, time
def calculate_interest(principal, rate, time):
    interest = (principal * rate * time) / 100
    return interest
def interest_calculator():
    print("\n--- Simple Interest Calculator ---")
    principal, rate, time = get_interest_details()
    interest = calculate_interest(principal, rate, time)
    print("Simple Interest:", round(interest, 2))
    print("Total Amount:", round(principal + interest, 2))
def get_bill_details():
    bill = float(input("Enter total bill amount: "))
    people = int(input("Enter number of people: "))
    return bill, people
def split_bill(bill, people):
    return bill / people
def bill_splitter():
    print("\n--- Bill Splitter ---")
    bill, people = get_bill_details()
    if people <= 0 or bill < 0:
        print("Please enter valid values!")
    else:
        amount = split_bill(bill, people)
        print("Each person should pay:", round(amount, 2))
def main():
    while True:
        print("\n1. Interest Calculator")
        print("2. Bill Splitter")
        print("3. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            interest_calculator()
        elif choice == "2":
            bill_splitter()
        elif choice == "3":
            print("Thank you!")
            break
        else:
            print("Invalid choice!")
if __name__ == "__main__":
    main()
