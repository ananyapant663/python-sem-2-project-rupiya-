from file_handler import FileHandler
from utils import Utils

import pandas as pd   # pandas — for reading CSV as a table and doing data operations
import numpy as np    # numpy — for doing math calculations on numbers

# default categories as a TUPLE — fixed, cannot be changed
DEFAULT_CATEGORIES = ("food", "travel", "study", "medical", "entertainment", "other")


# -------------------------------------------------------
# FUNCTION 1 — add_expense
# -------------------------------------------------------
class Expense:

    def __init__(self, user):
        self.user =  user
    
    def add_expense(self):
        print("\n--- ADD EXPENSE ---")

        while True:
            raw_amount = input("Enter amount spent :").strip()
            if Utils.validate_amount(raw_amount):
                amount= float(raw_amount)
                break
            else:
                print("Enter a valid positive number")

        print("\n Default Categories")
        for i , cat in enumerate(DEFAULT_CATEGORIES , start=1):
            print(f"  {i}.  {cat}")

        print("  or you may type you own")
        category = input("Enter category: ").strip().lower()

        if not category:
            category="other"

        while True:
            date= input ("enter date (YYYY-MM-DD): ").strip()
            if Utils.validate_date(date):
                break
            else:
                print("Use format YYYY-MM-DD like 2025-06-01")

        print("\nWas this expense a:")
        print("  1. Need  (essential like food, medicine)")
        print("  2. Want  (optional like movies, eating out)")

        while True:
            choice = input("Enter 1 or 2:"). strip()
            match choice:
                case "1":
                    necessity= "Need"
                    break
                case "2":
                    necessity = "Want"
                    break
                case _:
                    print("please enter  1 or 2")

        already_spend = FileHandler.get_total_spent(self.user.user_id)
        new_total_spend= already_spend +amount
        
        remaining = round(self.user.budget - new_total_spend, 2)


        if remaining < 0:
            print(f"WARNING: You are over budget by {abs(remaining)}")
        else:
            print(f"Budget remaining: {remaining}")

        record = {
            "UserID":       self.user.user_id,
            "Name":         self.user.name,
            "Amount":       str(amount),
            "Category":     category,
            "Date":         date,
            "Necessity":    necessity,
            "Total_Budget": str(self.user.budget),
            "Remaining":    str(remaining)
        }

        FileHandler.append_expense(record)
        print("Expense saved.")

    # -------------------------------------------------------
    # FUNCTION 2 — view_expense
    # -------------------------------------------------------

    def view_expense(self):
        print("\n--- MY EXPENSES ---")
        records    = FileHandler.read_expenses()
        my_records=[]
        for r in records:
            if r["UserID"] == self.user.user_id:
                my_records.append(r)

        if not my_records:
            print("no expenses yet")
            return 
        
        print(f"\n{'#':<4} {'Amount':>8} {'Category':<14} {'Date':<12} {'Necessity':<8}  {'Remaining':>10}")
        print("-" * 60)

        for i, r in enumerate(my_records, start=1):
            print(f"{i:<4} {float(r['Amount']):>8.2f}  {r['Category']:<14} {r['Date']:<12} {r['Necessity']:<8}  {float(r['Remaining']):>10.2f}")


        amounts= []
        for r in my_records:
            amounts.append(float(r["Amount"]))

        total= sum(amounts)
        total =round(total,2)

        print("-" * 60)
        print(f"TOTAL: {total}")


    # -------------------------------------------------------
    # FUNCTION 3 — summary
    # -------------------------------------------------------

    def summary(self):
        print("\n--- SPENDING SUMMARY ---")

        records    = FileHandler.read_expenses()
        my_records = []
        for r in records:
            if r["UserID"] == self.user.user_id:
                my_records.append(r)

        if not my_records:
            print("No expenses yet.")
            return
        result={}
        for r in my_records:
            category = r["Category"]
            amount= float(r["Amount"])
            result[category] = result.get(category, 0) + amount

        need_count=0
        want_count=0

        for r in my_records:
            if r["Necessity"] == "Need":
                need_count += 1
            else:
                want_count += 1 
        
        print(f"\n{'Category':<16} {'Total':>10}")
        print("-" * 30)
        for category, total in result.items():
            print(f"{category:<16} {round(total, 2):>10}")
        print("-" * 30)

        amounts = []
        for r in my_records:
            amounts.append(float(r["Amount"]))
        grand_total = round(sum(amounts), 2)

        print(f"GRAND TOTAL: {grand_total}")
        print(f"\nNeeds: {need_count}  |  Wants: {want_count}")

        last_remaining = float(my_records[-1]["Remaining"])
        print(f"Budget remaining: {round(last_remaining, 2)}")

    # -------------------------------------------------------
    # FUNCTION 4 — delete_expense
    # -------------------------------------------------------

    def delete_expense(self) :
        print("\n--- DELETE EXPENSE ---")
        records = FileHandler.read_expenses()
        my_records=[]
        for r in records:
            if r["UserID"]== self.user.user_id:
                my_records.append(r)

        if not my_records:
            print("No expenses to delete")
            return
        
        for i , r in enumerate(my_records, start=1):
            print(f"  {i}. {r['Amount']} | {r['Category']} | {r['Date']} | {r['Necessity']}")

        while True: 
            choice = input("\n Enter number to  deleted (0 to cancel): ").strip()
            if choice.isdigit():
                choice= int(choice)
                if choice== 0:
                    print("cancelled")
                    return
                if 1 <= choice <= len(my_records):
                    break
                else:
                    print(f"Enter a number between 1 and {len(my_records)}")
            else:
                print("Enter a number.")

        to_delete= my_records[choice-1]
        deleted = False
        new_records =[]

        for r in records:
            is_match =(
                r["UserID"]   == to_delete["UserID"]   and
                r["Amount"]   == to_delete["Amount"]   and
                r["Category"] == to_delete["Category"] and
                r["Date"]     == to_delete["Date"]
                )
            if is_match and not deleted:
                    deleted=True
                    continue
            new_records.append(r)
        FileHandler.write_expenses(new_records)
        print(f"Deleted: {to_delete['Amount']} | {to_delete['Category']} | {to_delete['Date']}")

    # -------------------------------------------------------
    # FUNCTION 5 — search_expense
    # -------------------------------------------------------

    def search_expense(self):
        print("\n--- SEARCH ---")
        print("  1. Search by category")
        print("  2. Search by date")

        choice  = input("Enter choice: ").strip()
        records = FileHandler.read_expenses()

        my_records=[]
        for r in records:
            if r["UserID"] == self.user.user_id:
                my_records.append(r)

        if not my_records:
            print("No expenses yet.")
            return
        results= []

        if choice == "1":
            keyword = input("Enter category keyword: ").strip().lower()
            for r in my_records:
                if keyword in r["Category"].lower():
                    results.append(r)

        elif choice == "2":
            date = input("Enter date (YYYY-MM-DD): ").strip()
            for r in my_records:
                if r["Date"] == date:
                    results.append(r)

        else:
            print("Invalid choice.")
            return

        if not results:
            print("No matching expenses found.")
            return

        print(f"\nFound {len(results)} result(s):\n")
        for i, r in enumerate(results, start=1):
            print(f"  {i}. {r['Amount']} | {r['Category']} | {r['Date']} | {r['Necessity']} | Remaining: {r['Remaining']}")



    # -------------------------------------------------------
    # FUNCTION 6 — expense_analysis
    # -------------------------------------------------------

    def expense_analysis(self):
        print("\n--- EXPENSE ANALYSIS ---")

        df = pd.read_csv("expenses.csv")
        #df[df["UserID"] == user_id] keeps only this user's rows
        # .copy() makes a fresh copy so we can safely modify it
        my_df = df[df["UserID"] == self.user.user_id].copy()

        if my_df.empty:
            print("No expenses found. Add some first.")
            return
        
        # convert Amount column from text to numbers
        my_df["Amount"] = my_df["Amount"].astype(float)

        # 1. show the full table
        print("\n-- Expense Table (DataFrame) --")
        print(my_df[["Amount", "Category", "Date", "Necessity", "Remaining"]].to_string(index=False))

    # 2. head and tail
        print("\n-- First 2 rows (head) --")
        print(my_df[["Amount", "Category", "Date"]].head(2).to_string(index=False)) # index=False to not show row number while printing. to enhance presentation
        print("\n-- Last 2 rows (tail) --")
        print(my_df[["Amount", "Category", "Date"]].tail(2).to_string(index=False))

    # 3. Amount as a Series — a single column from the DataFrame
        amount_series = my_df["Amount"]
        print(f"\n-- Amount Series --")
        print(f"sum  : {round(amount_series.sum(), 2)}")
        print(f"mean : {round(amount_series.mean(), 2)}")
        print(f"max  : {round(amount_series.max(), 2)}")
        print(f"min  : {round(amount_series.min(), 2)}")

    # 4. missing data check
        print("\n-- Missing data check --")
        print(my_df.isnull().sum().to_string())
        my_df = my_df.fillna(0) #.fillna(0) fills any empty cells with 0

    #5. combining two DataFrames
        need_df     = my_df[my_df["Necessity"] == "Need"]
        want_df     = my_df[my_df["Necessity"] == "Want"]
        combined_df = pd.concat([need_df, want_df])
        print(f"\n-- Combining Need + Want DataFrames --")
        print(f"Need: {len(need_df)} rows | Want: {len(want_df)} rows | Combined: {len(combined_df)} rows")

    # ── NUMPY SECTION ──────────────────────────────────

        print("\n-- NUMPY ANALYSIS --")

        # create a numpy array from the Amount column
        amounts = np.array(my_df["Amount"].tolist())

        # array attributes
        print(f"\nArray   : {amounts}")
        print(f"shape   : {amounts.shape}")   # how many items
        print(f"dtype   : {amounts.dtype}")   # what type — float64 etc
        print(f"size    : {amounts.size}")    # total number of elements
        print(f"ndim    : {amounts.ndim}")    # number of dimensions

    # special array creation
        print(f"\nzeros(4)        : {np.zeros(4)}")  #Creates an array of 4 zeros
        print(f"ones(4)         : {np.ones(4)}")     #Creates an array of 4 ones
        print(f"arange(1,6)     : {np.arange(1, 6)}") #Starts from 1, stops before 6 this is like range
        print(f"linspace(0,100,5): {np.linspace(0, 100, 5)}")  #Creates 5 evenly spaced numbers between 0 and 100
        print(f"random(4)       : {np.random.randint(10, 500, size=4)}")  #Generates 4 random integers between 10 and 499
        print(f"empty(3)        : {np.empty(3).round(2)}") #Creates array of size 3 WITHOUT initializing values so they are garbage values


    #reshape
        base     = np.arange(1, 7)
        reshaped = base.reshape(2, 3) # changes the dimension of the data without changingn the data
        print(f"\nreshape [1,2,3,4,5,6] into 2x3:\n{reshaped}")

    # statistical functions
        print(f"\nsum   : {round(np.sum(amounts), 2)}")
        print(f"mean  : {round(np.mean(amounts), 2)}")
        print(f"std   : {round(np.std(amounts), 2)}")
        print(f"max   : {round(np.max(amounts), 2)}")
        print(f"min   : {round(np.min(amounts), 2)}")

    #broadcasting = one number applied to whole array at once
        print(f"\nbroadcasting — add 100 to all : {amounts + 100}")
        print(f"broadcasting — multiply by 2  : {amounts * 2}")

        print("\n--- Analysis Complete ---")
        

            

                









            






            






