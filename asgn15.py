def print_words_on_new_line(sentence):
    
    words = sentence.split()
    
    print("\n--- Words on New Line ---")
    
    
    for word in words:
        print(word)
    
    print("-------------------------")


user_sentence = input("Please enter a sentence: ")
print_words_on_new_line(user_sentence)