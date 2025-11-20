import os

def clear():
    if os.name == 'nt': #Windows
        os.system('cls') #Linux/MacOs
    else:
        os.environ['TERM'] = 'xterm-color'
        os.system('clear')