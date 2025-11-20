from datetime import date
from account import account
import screenClear

print(f"{'Today is:' :>20} {date.today().strftime('%b %d, %Y')}")
print("-" * 33)
print("{:^33}".format("Menu"))
print("1. Create an account")
print("2. Login\n")

UserNumber = input("Select menu number:")
screenClear.clear()
success = account.process(UserNumber)
if success:
    print('xexe')
