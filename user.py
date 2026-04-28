from file_handler import FileHandler
from utils import Utils
import time


# -------------------------------------------------------
# FUNCTION 1 — register_user
# -------------------------------------------------------

class User:
    def __init__(self):
        self.user_id = None  
        self.name    = None   
        self.budget  = None   
    
    def register_user(self):
        print("\n--- REGISTER ---")
        name = input("Enter your name: ").strip()
        if not name:
            print("name can not be empty")
            return 
        
        users = FileHandler.read_users() 

        for user in users:
            data= user.strip().split("|")

            if len(data)>=2:
                if data[1].lower()== name.lower():
                    print("The name already exixts. please login")
                    return 
            
        question= input("enter a security question: ").strip()
        answer = input("enter the answer").strip().lower()

        user_id = Utils.generate_user_id(name)
        
        existing_ids = set()
        for user in users :
            data= user.strip().split("|")
            if len(data)>=1:
                existing_ids.add(data[0])

        while user_id in existing_ids:
            user_id = Utils.generate_user_id(name)

        line = f"{user_id}|{name}|{question}|{answer}"
        FileHandler.append_user(line)

        print(f"\nRegistration successful!")
        print(f"Your User ID is: {user_id}")
        print("Save this ID — you need it to login.")


    # -------------------------------------------------------
    # FUNCTION 2 — login_user
    # -------------------------------------------------------

    def login_user(self):
        print("\n--- LOGIN ---")

        if time.time()< Utils.lockout_until: # time.time gives the current time and it checks if user is locked out 

            wait= int(Utils.lockout_until - time.time())  # seconds remaining 
            print(f"Account locked. Please wait {wait} seconds.")
            Utils.lockout_countdown(wait) 
            return False
        name  = input("Enter your name: ").strip()
        user_id = input("Enter your User ID: ").strip().upper()

        users= FileHandler.read_users()
        matched_user = None  # this will store the found user's data and starts as None

        for user in users:
            data= user.strip().split("|")

            if len(data) <4:
                continue

            if data[0]== user_id and data[1].lower() == name.lower():
                matched_user =data # found the user 
                break               # so stop searching

        if matched_user is None: # is None = identity operator
            Utils.failed_attempts +=1
            remaining = Utils.MAX_ATTEMPTS - Utils.failed_attempts

            print(f"Wrong name or ID. Attemps left : {remaining}")
            
            if Utils.failed_attempts >= Utils.MAX_ATTEMPTS:
                    Utils.lockout_until = time.time()+ Utils.LOCKOUT_SECONDS
                    Utils.failed_attempts=0
                    print(f"Too many worng attempts . Locked out for {Utils.LOCKOUT_SECONDS} seconds")
                    Utils.lockout_countdown(Utils.LOCKOUT_SECONDS)

            return False
            
        Utils.failed_attempts=0
        Utils.lockout_until =0.0

        print(f"\n Welcome To RUPIYA, {matched_user[1]}")

        print("\n--- BUDGET SETUP ---")
        while True:
            raw= input("Enter your total budget (e.g. 2000): ").strip()
            if Utils.validate_amount(raw):
                budget =float(raw)
                break
            else:
                print("Please enter a valid positive number")

        print(f"Budget set: {budget}")
        

        self.user_id = user_id
        self.name    = matched_user[1]
        self.budget  = budget
        return True 
    

    def logout(self):
        # Resets the stored data back to None
        # Called when user selects Logout from dashboard
        self.user_id = None
        self.name    = None
        self.budget  = None
    
    # -------------------------------------------------------
    # FUNCTION 3 — forgot_id
    # -------------------------------------------------------

    def forgot_id(self):
        print("\n--- FORGOT ID ---")
        name  = input("Enter your registered name: ").strip()
        users =FileHandler.read_users()

        for user in users:
            data =user.strip().split("|")

            if len(data)<4:
                continue

            if data[1].lower()== name.lower():
                print(f"Security Question: {data[2]}")
                answer = input("Your answer: ").strip().lower()

                

                if answer==  data[3].lower():
                    print(f"Your user ID is : {data[0]}")

                else:
                    print("Wrong answer")

                return #exit after finding the user
        print(" No user found with that name ")







            










