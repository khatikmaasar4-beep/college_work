def count_characters(input_string):
    """
    Counts the number of vowels, consonants, digits, and spaces in a string.
    """
   
    vowels = 0
    consonants = 0
    digits = 0
    spaces = 0

    
    vowel_set = "aeiou"

    
    for char in input_string:
        
        char_lower = char.lower()

        
        if char.isdigit():
            digits += 1
        
        
        elif char.isspace():
            spaces += 1
            
        
        elif char_lower.isalpha():
            if char_lower in vowel_set:
                vowels += 1
            else:
                consonants += 1
                
        
    print("-" * 30)
    print(f"Original String: '{input_string}'")
    print("-" * 30)
    print(f"Vowels:      {vowels}")
    print(f"Consonants:  {consonants}")
    print(f"Digits:      {digits}")
    print(f"Spaces:      {spaces}")
    print("-" * 30)


user_input = input("Please enter a string: ")


count_characters(user_input)
    