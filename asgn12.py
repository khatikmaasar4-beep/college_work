#a = input("enter the string")
def check_palindrome_basic(a):
    
    reversed_word = a[::-1]
    
    
    if a == reversed_word:
        print(f"'{a}' is a PALINDROME.")
    else:
        print(f"'{a}' is NOT a palindrome.")
       

check_palindrome_basic("level") 
check_palindrome_basic("Python")