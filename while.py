import random
three_digit=random.randrange(100,999)
print(three_digit);print(type(three_digit))
tries=10
print("the number is with two zero number")
while tries>0 and tries<=10:
    
    user=input("entern any number three digit number")
    
    if len(user) == 3:
        tries = tries-1
        if int(user) == three_digit:
            print("correct guess")
            # break
        else:
           
            for x in str(three_digit):
                for y in str(user):
                    print(x, y)
                    if x[0] == y[0] and x[1] == y[1] and x[2] == y[2]:
                        print("your number is correct")
                    break
            
            print(f"you have only{tries}left")
    else:
        print(f"enter 3 digit number you enteered {len(user)}digit")

            