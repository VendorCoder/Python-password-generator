import random
import string

#Note by me: my first python program made without using ai

length = int(input("Enter length: "))


def is_int(x):
    return isinstance(x, int) and not isinstance(x, bool)


def check():
    if is_int(length) is False:
        print("integer")
        quit()
    else:
        pass
check()

def gen():
    return (random.choice(string.digits + string.ascii_letters))


def prnt():
    for i in range (length):
        
        print(gen() , sep="; ", end="")
        
    print(" ")

prnt()
