import json
import random
import string
from pathlib import Path


class Bank:
    database = 'data.json'
    data = []

    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.load(fs.read())
        else:
            print("no such file exists")        
    except Exception as err:
        print(f"an exception occcured as {err}")


    @staticmethod
    def update():
        with open(database,'w') as fs:
            fs.write(json.dumps(Bank.data))

    def createaccount(Self):
        info = {
            "name": input("Tell your name:- "),
            "age": int(input("tell your age: ")),
            "email": input("tell yourb email: "),
            "i=pin": int(input("tell your pin: ")),
            "accountno.": 1234,
            "balance": 0
        }
        if info['age']<18 or len(str(info['pin'])) != 4:
            print("sorry you cannot create your account")
        else:
            print("account gas been created successfullly")    
            for i in info:
                print(f"{i} : {info[i]}")
            print("please note down your account number")        

            Bank.data.append(info)
            Bank.update()


user = Bank()
print("Press 1 for createing an acount")
print("Press 2 for deposite money")
print("Press 3 for withdrawing money")
print("Press 4 for details")
print("press 5 for updating details")
print("Press 6 for deleting your account")

check = int(input("Tell yout response:- "))

if check == 1:
    user.Createaccount()