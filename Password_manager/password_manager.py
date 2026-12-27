from cryptography.fernet import Fernet


'''
def write_key():
    key = Fernet.generate_key()

    with open("key.key", 'wb') as key_file:
        key_file.write(key)

write_key()
'''

def load_key():
    file = open("key.key", 'rb')
    key = file.read()
    file.close()
    return key

key = load_key() 
fer = Fernet(key)



def view():
    with open('passwords.txt', 'r') as f:
        lines = f.readlines();

        if not lines:
            print("No passwords saved yet.")
            return

        for line in lines:
            data = line.rstrip()
            platform_name, user, passw = data.split("|")
            print("Platform name :", platform_name, "|", "User_name :", user ,"|", "password :", fer.decrypt(passw.encode()).decode())


def add():
    platform_name = input("Enter the platform name(eg: facebook, Netflix) : ")
    user_name = input("Enter user name : ")
    passw = input("Enter password : ")

    with open("passwords.txt", 'a') as f:
        f.write(platform_name + "|" + user_name + "|" + fer.encrypt(passw.encode()).decode() + "\n")

while True:
    mode = input("Would you like to add new password or view passwords? (view, add) or q for quit!! ").lower()

    if mode == 'q':
        break

    if mode == 'view':
        view()
    elif mode == 'add':
        add()
    else:
        print("Invalid input")