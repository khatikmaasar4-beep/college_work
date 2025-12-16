import random
three_digit=random.randrange(100,999)
tries=10
print("the number is with two zero number")
while tries>0 and tries<=10:
    user=input("enter any tree digit number")

    if len(user) == 3:
        tries = tries-1
        if int(user) == three_digit:
            for x in