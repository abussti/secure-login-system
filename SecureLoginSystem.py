import os.path
import hashlib
import stdiomask
import re
import json
import time

stored_accounts = {}

#this function checks if the file exists and creates it
def load_users():
    global stored_accounts
    #creates users file
    if os.path.exists('users.json'):
        with open('users.json', 'r') as f:
            stored_accounts = json.load(f)
    else:
        with open('users.json', 'w') as f:
            json.dump(stored_accounts, f)

#this function loads the file into data
def save_users():
    global stored_accounts
    with open('users.json', 'w') as f:
        json.dump(stored_accounts, f)

#this function checks if the password is strong
def strong_password(pw):
    return (len(pw) > 5 and
            re.search(r"[0-9]", pw) and
            re.search(r"[!@*&]", pw) and
            re.search(r"[a-z]", pw) and
            re.search(r"[A-Z]", pw))

#this function hashes the password
def hash_password(pw):
    h = hashlib.new("SHA256")
    h.update(pw.encode())
    return h.hexdigest()

#this function creates an account for the user
def register():
    pw = ""
    while True:
        username = input("Enter your username: ").strip().lower()
        #checks if user exists
        if username in stored_accounts:
            print("Username already exists")
            continue
        pw = stdiomask.getpass("Enter your password: ")
        #checks if password is strong enough
        if strong_password(pw):
            #checks if username is in password
            if username.lower() in pw.lower():
                print("Password cannot contain your username. Please choose a different password.")
                continue
            print("Password created successfully")
            break
        else:
            print("Password is too weak! Make sure it has:")
            print("- At least 6 characters")
            print("- At least one digit [0-9]")
            print("- At least one uppercase letter [A-Z]")
            print("- At least one lowercase letter [a-z]")
            print("- At least one special character (!,@,*,&)")

    #hashes password
    pw = hash_password(pw)
    stored_accounts[username] = {
        "password_hash": pw,
        "failed_attempts": 0,
        "lock_until": 0
    }
    save_users()

def login():
    while True:
        username = input("Enter your username: ").strip().lower()
        password = stdiomask.getpass("Enter your password: ")

        # Check if user exists
        if username not in stored_accounts:
            print("Username or password is incorrect.")
            continue

        # Initialize fields if missing (safety)
        user_data = stored_accounts[username]
        if "failed_attempts" not in user_data:
            user_data["failed_attempts"] = 0
        if "lock_until" not in user_data:
            user_data["lock_until"] = 0

        # Check if account is locked
        if time.time() < user_data["lock_until"]:
            remaining = int(user_data["lock_until"] - time.time())
            print(f"Your account is temporarily locked. Try again in {remaining} seconds.")
            continue

        # Check password
        if hash_password(password) == user_data["password_hash"]:
            print("Login successful!")
            user_data["failed_attempts"] = 0
            save_users()
            break
        else:
            user_data["failed_attempts"] += 1
            save_users()
            attempts_left = max(5 - user_data["failed_attempts"], 0)
            print(f"Incorrect password. Attempts left: {attempts_left}")

            # Lock account if failed attempts exceed limit
            if user_data["failed_attempts"] >= 5:
                user_data["lock_until"] = time.time() + 900  # 15 minutes lock
                save_users()
                print("Too many failed attempts. Your account is now locked for 15 minutes.")

def main():
    load_users()
    print("Welcome to Secure Login System")
    print("-"*50)
    while True:
        print("1. Register to Secure Login System")
        print("2. Login to Secure Login System")
        print("3. Exit")
        try:
            choice = int(input("Select an option: "))
        except ValueError:
            print("Invalid input. Please try again.")
            continue
        if choice == 1:
            register()
        elif choice == 2:
            login()
        elif choice == 3:
            break

if __name__ == '__main__':
    main()