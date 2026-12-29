import pandas as pd
import os

file_path = "Database/users.csv"

# Agar file nahi hai to create karo
if not os.path.exists(file_path):
    df = pd.DataFrame(columns=["User_ID", "Name", "Email", "Password"])
    df.to_csv(file_path, index=False)




# Signup Function
def signup():

    user_id = input("Enter User ID : ")
    name = input("Enter Name : ")
    email = input("Enter Email : ").strip().lower()
    password = input("Enter Password : ")

    data = pd.read_csv(file_path)

    # Email already exists?
    if email in data["Email"].values:
        print("Email Already Registered")
        return

    new_user = pd.DataFrame({
        "User_ID":[user_id],
        "Name":[name],
        "Email":[email],
        "Password":[password]
    })

    data = pd.concat([data,new_user],ignore_index=True)

    data.to_csv(file_path,index=False)

    print("\nSignup Successful\n")




# Login Function
def login():

    email = input("Enter Email : ").strip().lower()
    password = input("Enter Password : ").strip()

    data = pd.read_csv(file_path)

    # Convert columns to string
    data["Email"] = data["Email"].astype(str).str.strip().str.lower()
    data["Password"] = data["Password"].astype(str).str.strip()

    user = data[
        (data["Email"] == email) &
        (data["Password"] == password)
    ]

    if user.empty:
        print("\nInvalid Email or Password\n")
    else:
        print("\nLogin Successful\n")


# Main Code
while True:

    print("\n===== LOGIN SYSTEM =====")

    print("1. Signup")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter Choice : ")

    if choice == "1":
        signup()

    elif choice == "2":
        login()

    elif choice == "3":
        print("Thank You")
        break

    else:
        print("Invalid Choice")