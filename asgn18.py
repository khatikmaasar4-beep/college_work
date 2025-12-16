def remove_duplicate_chars(input_string):
    
    seen = set()
    
    result = []
    
    for char in input_string:
       
        if char not in seen:
            
            result.append(char)
            
            seen.add(char)
            
    
    return "".join(result)


my_string = "programming"
unique_string = remove_duplicate_chars(my_string)

print(f"Original String: {my_string}")
print(f"Unique Characters: {unique_string}")