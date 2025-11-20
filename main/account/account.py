import os

def process(selection):
    if selection == "1":
        while True:
            if create():
                break
        return True

    if selection == "2":
        while True:
            if login():
                break
        return True
    return None

def create():
    username = input("Enter username:")  # Iryna
    filename = username + ".txt"
    try:
        with open(filename, 'x') as file:
            file.write("This file is created exclusively.")  # write in file
        print(f"Account {username} created successfully.")
        return True
    except FileExistsError:
        print(f"Account {username} already exists. Please choose another one.")
        return False

def login():
    username = input("Enter username:")
    filename = username + ".txt"
    file_path = filename

    if os.path.exists(file_path):
        print(f"The file '{file_path}' exists.")
        print("xexe")
        return True
    else:
        print(f"The file '{file_path}' does not exist. Try another option")
        return False






