def calculate_sum_loop(data_list):
    
    total = 0
    
    
    for element in data_list:
        total = total + element 
        
    return total

my_numbers = [10, 5, 20, 8, 2]
result = calculate_sum_loop(my_numbers)

print(f"The list is: {my_numbers}")
print(f"The calculated sum is: {result}") 
