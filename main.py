import auth_package.database as database
from user_crud import read_all_users , add_user
import sys


add_user("test1@qa.com", "Ammu", 24)
add_user("test2@qa.com", "Malu", 20)
read_all_users()

print(sys.path)
print("user_db" in database.__dict__)
print(database.__dict__.get("__name__"))
print(database.__dict__)