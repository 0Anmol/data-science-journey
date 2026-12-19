import json
import random
import string
from pathlib import Path


class Bank:
    # Always use the data.json that sits next to this file,
    # no matter which folder you run the script from.
    database = Path(__file__).parent / 'data.json'
    data = []

    try:
        if database.exists():
            with open(database) as fs:
                content = fs.read()
                if content.strip():          # empty file -> keep data = []
                    data = json.loads(content)
        else:
            print("no such file exists")
    except Exception as err:
        print(f"an exception occurred as {err}")

    @classmethod
    def __update(cls):
        with open(cls.database, 'w') as fs:
            fs.write(json.dumps(cls.data))

    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters, k=3)
        num = random.choices(string.digits, k=3)
        spchar = random.choices("!@#$%^&*", k=1)
        id = alpha + num + spchar
        random.shuffle(id)
        return "".join(id)

    def Createaccount(self):
        info = {
            "name": input("Tell your name:- "),
            "age": int(input("tell your age: ")),
            "email": input("tell your email: "),
            "pin": int(input("tell your 4 digit pin: ")),
            "accountno.": Bank.__accountgenerate(),
            "balance": 0
        }
        if info['age'] < 18 or len(str(info['pin'])) != 4:
            print("sorry you cannot create your account")
        else:
            print("account has been created successfully")
            for i in info:
                print(f"{i} : {info[i]}")
            print("please note down your account number")

            Bank.data.append(info)
            Bank.__update()

    def depositmoney(self):
        accnumber = input("please tell your acc. no.: ")
        pin = int(input("please tell your pin number: "))

        userdata = [i for i in Bank.data if str(i['accountno.']) == accnumber and i['pin'] == pin]

        if not userdata:
            print("sorry no data found")
        else:
            amount = int(input("how much you want to deposit: "))
            if amount <= 0:
                print("amount must be more than 0")
            elif amount > 10000:
                print("Sorry the amount is too much, you can only deposit up to 10000")
            else:
                userdata[0]['balance'] += amount
                Bank.__update()
                print("amount deposited successfully")

    def withdrawmoney(self):
        accnumber = input("please tell your acc. no.: ")
        pin = int(input("please tell your pin number: "))

        userdata = [i for i in Bank.data if str(i['accountno.']) == accnumber and i['pin'] == pin]

        if not userdata:
            print("sorry no data found")
        else:
            amount = int(input("how much you want to withdraw: "))
            if userdata[0]['balance'] < amount:
                print("Sorry you don't have that much money")
            
            else:
                userdata[0]['balance'] -= amount
                Bank.__update()
                print("amount withdrew successfully")


    def showdetails(Self):

        accnumber = input("pleae tell your account number ")
        pin = int(input("please tell your PIN "))            

        userdata = [i for i in Bank.data if i['accountno.'] == accnumber and i['pin'] == pin] 

        print("Your INFO: \n\n\n\n")
        for i in userdata[0]:
            print(f"{i} : {userdata[0][i]}")


user = Bank()
print("Press 1 for creating an account")
print("Press 2 for deposit money")
print("Press 3 for withdrawing money")
print("Press 4 for details")
print("Press 5 for updating details")
print("Press 6 for deleting your account")

check = int(input("Tell your response:- "))

if check == 1:
    user.Createaccount()

if check == 2:
    user.depositmoney()

if check == 3:
    user.withdrawmoney()

if check == 4:
    user.showdetails()

    
