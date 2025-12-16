def count_char_occurrence(input_string, character_to_find):
    """
    Counts the occurrences of a specific character in a string.
    """
    
    count = input_string.count(character_to_find)
    
   
    print(f"String: '{input_string}'")
    print(f"Character to find: '{character_to_find}'")
    print(f"The character '{character_to_find}' appears {count} time(s).")


sentence = "programming is fun and powerful"
char = "m"
count_char_occurrence(sentence, char)


sentence_2 = "Apple Pie"
char_2 = "p" 
count_char_occurrence(sentence_2, char_2)


sentence_3 = "Alligators are Awesome"
char_3 = "a"
count_char_occurrence(sentence_3.lower(), char_3)