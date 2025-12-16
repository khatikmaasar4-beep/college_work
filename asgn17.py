def find_longest_word_basic(sentence):
    
    words = sentence.split()
    
    
    longest = ""
    
    
    for word in words:
        
        if len(word) > len(longest):
            
            
   
         return longest


my_sentence = "Coding is fun and sometimes challenging"
result = find_longest_word_basic(my_sentence)

print(f"The longest word is: {result}")