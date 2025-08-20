def calculate_discount(price,discount_percent):
    if discount_percent >=20:
        discount_amount=price *(discount_percent /100)
        return price-discount_amount
    else :
        return price

def display_menu():
    print("\n DISCOUNT CALCULATOR MENU")
    print("1. Calculate Discounted Price")
    print("2. Exit")

def main():
    while True:
        display_menu()
        choice=input("Enter your choice (1 or 2): ")
        if choice=="1":
            try:
                price=float(input("Enter the original price: ksh "))
                discount_percent=float(input("Enter the discount percentage: "))

                final_price=calculate_discount(price,discount_percent)

                if discount_percent >= 20:
                    print(f"\n Discount applied! Final price: ksh {final_price: .2f}")
                else:
                    print(f"\n Discount too low. original price remains: ksh {price: .2f}")
            except ValueError:
                print("Invalid input. Please enter numeric values.")
        elif choice=="2":
            print("exiting the programe. have a great day!")
            break
        else:
            print("Invalid choice. Please select 1 or 2.")
if __name__ == "__main__":
    main()                                