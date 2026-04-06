from auth_package.database import user_db

# read all users 
def read_all_users():
    if not user_db:
        print("No data")
    else:
        for email in user_db:
            print(email)

    for email in user_db:
        print("Email:", email)
        print("Name:", user_db[email]["name"])
        print("Age:", user_db[email]["age"])
        print("-------------------")