my=[1,2,2,3,4]
count={}
for x in my:
    if x in my:
        count[x]+= 1
    else:
        count[x]= 1
print(count)

        
        

