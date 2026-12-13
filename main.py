def main(): bill ammount = float(input("Enter the bill amount: "))
    tip_percentage = float(input("Enter the tip percentage (e.g., 15 for 15%): "))
    tip_amount = bill_amount * (tip_percentage / 100)                                                                   
    total_amount = bill_amount + tip_amount
    print(f"Tip amount: ${tip_amount:.2f}")         
    print(f"Total amount to be paid: ${total_amount:.2f}")

if __name__ == "__main__":
    main()      


                        