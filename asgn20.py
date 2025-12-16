my= [1,2,2,3]
check=[]
for x in my:
    if x not in check:
        check.append(x)
        print(x)