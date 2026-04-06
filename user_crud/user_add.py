from auth_package.database import user_db

# add user
def add_user(email, name, age):
    if email in user_db:
        print("User already exists.")
    else:
        user_db[email] = {
            "name": name,
            "age": age
        }
        print("User added.")