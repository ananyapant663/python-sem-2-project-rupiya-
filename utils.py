#utils.py- It acts jsut like a tool box for the program 

import random # for geberating random numbers  
import re     #for cheacking date format
import time    #for pausing the program during the lock out

class Utils:
    MAX_ATTEMPTS =3
    LOCKOUT_SECONDS=30

    failed_attempts=0
    lockout_until=0.0

    #================
    #FUNCTION 1
    #================

    @staticmethod   
    def generate_user_id(name):
        prefix= name[:2]
        prefix=prefix.upper()

        number=random.randint(100,999)
        return prefix+ str(number)

    #================
    #FUNCTION2
    #================
    @staticmethod   

    def validate_date(date):
        pattern =r"\d{4}-\d{2}-\d{2}"
        

        return bool(re.fullmatch(pattern, date))

    #================
    #FUNCTION3
    #================
    @staticmethod   

    def validate_amount(amount):
        try:
            amount=float(amount)
            if amount>0:
                return True
            
            else:
                return False
            
        except ValueError:
            return False
        

    #===========================
    #LOCKOUT SYSTEM
    #===========================



    #===============================
    #FUNCTION 4 -lockout_countdown
    #===============================
    @staticmethod   

    def lockout_countdown(seconds):
        for remaining in range(seconds, 0, -1):
            print(f"  Locked out. Try again in {remaining} seconds...", flush=True)
            time.sleep(1)
        print("  Lockout over. You may try again.\n")