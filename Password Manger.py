import os
from cryptography.fernet import Fernet

# Create key.key if not exists
if not os.path.exists("key.key"):
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)

# Load the key
def load_key():
    with open("key.key", "rb") as file:
        return file.read()

key = load_key()
fer = Fernet(key)
def view():
    with open("password.txt",'r') as f:
        for line in f.readlines():
            data = line.rstrip()
            name,pas =data.split("|")
            print("name:",name,"password:",fer.decrypt(pas.encode()).decode())




def add():
    name=input("Enter name? ")
    pas = input("Enter password? ")
    with open("password.txt", 'a') as f:
        f.write(name + "|" + fer.encrypt(pas.encode()).decode() + "\n")
        

while True:
    mode = input("Do you want to add or view or quit ? type only (add or view or q for quit)")
    if mode == "q":
        break
    if mode == "add":
        add()
    elif mode == "view":
        view()
    else:
        print("Invaild Choose")
        continue