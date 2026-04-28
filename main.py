# main.py
from user    import User
from expense import Expense

user_obj    = User()
expense_obj = Expense(user_obj)

if __name__ == "__main__":

    print("=" * 40)
    print("   EXPENSE TRACKER")
    print("=" * 40)

    # OUTER LOOP — keeps the main menu running
    while True:

        print("\n1. Register")
        print("2. Login")
        print("3. Forgot ID")
        print("4. Exit")

        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            user_obj.register_user()

        elif choice == "2":
            success = user_obj.login_user() #login_user() stores data in user_obj
            #      and returns True  or False 
            if not success:
                continue
                # login failed → go back to main menu

            

            # INNER LOOP — dashboard after login
            while True:

                print(f"\n--- DASHBOARD ({user_obj.name}) ---")
                print("1. Add Expense")
                print("2. View Expenses")
                print("3. Summary")
                print("4. Delete Expense")
                print("5. Search")
                print("6. Expense Analysis")   
                print("7. Logout")

                ch = input("\nEnter choice: ").strip()

                match ch:
                    case "1":
                        expense_obj.add_expense() #Expense uses self.user
                    case "2":
                        expense_obj.view_expense()
                    case "3":
                        expense_obj.summary()
                    case "4":
                        expense_obj.delete_expense()
                    case "5":
                        expense_obj.search_expense()
                    case "6":
                        expense_obj.expense_analysis()   
                    case "7":
                        print(f"\nLogged out. Goodbye {user_obj.name}!")
                        user_obj.logout()
                        # logout() resets user_id/name/budget to None
                        # so the object is clean for next login
                        break   # exits inner loop, goes back to outer menu
                    case _:
                        print("Enter a number 1 to 7.")

        elif choice == "3":
            user_obj.forgot_id()

        elif choice == "4":
            print("\nGoodbye!")
            break   # exits outer loop, program ends

        else:
            print("Enter 1, 2, 3 or 4.")
