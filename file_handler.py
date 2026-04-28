import os 
import csv 
import pandas as pd
class FileHandler:
    USERS_FILE    = "users.txt"
    EXPENSES_FILE = "expenses.csv"

    #column name for the csv file
    CSV_HEADERS = ["UserID", "Name", "Amount", "Category", "Date", "Necessity", "Total_Budget", "Remaining"]

    # -------------------------------------------------------
    # FUNCTION 1 — ensure_file
    # -------------------------------------------------------
    @staticmethod
    def ensure_file(filename, is_csv = False):
        if not os.path.exists(filename):  #if file does not exist
            with open(filename, "w" , newline="") as f:
                if is_csv:
                    writer =csv.writer(f)
                    writer.writerow(FileHandler.CSV_HEADERS)

                else:
                    pass # only an empty file and nothing to write in it 


    # -------------------------------------------------------
    # FUNCTION 2 — read_users
    # -------------------------------------------------------
    @staticmethod
    def read_users():
        FileHandler.ensure_file(FileHandler.USERS_FILE)
        try:
            with open (FileHandler.USERS_FILE, "r") as f:
                return f.readlines() #returns list of lines 
        except OSError as e :
            print("error :",e)
            return []
        finally:
            print("file operation completed")

    #-------------------------------------------------------
    # FUNCTION 3 — write_users
    # -------------------------------------------------------
    @staticmethod
    def write_users(lines):
        try:
            with open (FileHandler.USERS_FILE ,"w") as f:
                for line in lines:
                    if not line.endswith("\n"):
                        line= line+"\n"
                    f.write(line)
        except OSError as e:
            print("Error :",e) 


    # -------------------------------------------------------
    # FUNCTION 4 — append_user
    # -------------------------------------------------------
    @staticmethod
    def append_user(line):
        try:
            with open(FileHandler.USERS_FILE , "a") as f:
                f.write(line+ "\n")
        except OSError as e: 
            print("errror :",e)


    # -------------------------------------------------------
    # FUNCTION 5 — read_expenses
    # -------------------------------------------------------
    @staticmethod
    def read_expenses():
        FileHandler.ensure_file(FileHandler.EXPENSES_FILE , is_csv=True)
        try:
            with open(FileHandler.EXPENSES_FILE, "r",newline="") as f:
                            reader = csv.DictReader(f)  # reads CSV, uses headers as keys and amke a dict
                            return list(reader)
        except OSError as e:
            print("error",e)
            return []
            
    # -------------------------------------------------------
    # FUNCTION 6 — read_expenses_pandas
    # -------------------------------------------------------
    @staticmethod
    def read_expenses_pandas():
        FileHandler.ensure_file(FileHandler.EXPENSES_FILE, is_csv=True)
        try:
            df=pd.read_csv(FileHandler.EXPENSES_FILE)
            return df
        except OSError as e:
            print("error:",e)
            return pd.DataFrame()
        

    # -------------------------------------------------------
    # FUNCTION 7 — append_expense
    # -------------------------------------------------------
    
    @staticmethod
    def append_expense(record):
        FileHandler.ensure_file(FileHandler.EXPENSES_FILE, is_csv=True)
        try:
            with open(FileHandler.EXPENSES_FILE, "a" , newline="") as f:
                writer=csv.DictWriter(f, fieldnames=FileHandler.CSV_HEADERS )
                writer.writerow(record) # write the dictionary as one CSV row
        except OSError as e:
            print("error:",e)


    # -------------------------------------------------------
    # FUNCTION 8 — write_expenses
    # -------------------------------------------------------

    def write_expenses(records):
        try:
            with open(FileHandler.EXPENSES_FILE, "w", newline="") as f:
                writer=csv.DictWriter (f, fieldnames=FileHandler.CSV_HEADERS)
                writer.writeheader()
                writer.writerows(records)

        except OSError as e:
            print("error : ",e)


    # -------------------------------------------------------
    # FUNCTION 9 — get_total_spent
    # -------------------------------------------------------

    def get_total_spent(user_id):
        records = FileHandler.read_expenses()
        total =0.0

        for record in records:
            if record["UserID"] == user_id:
                total =total+ float(record["Amount"])

        return total









                




        
            
            
            



