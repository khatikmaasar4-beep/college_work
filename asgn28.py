def calculate_product_loop(data_list):
    # Initialize the product to 1
    product = 1
    
    # Iterate through each element in the list
    for element in data_list:
        product = product * element  # or product *= element
        
    return product

my_numbers = [2, 3, 5, 4]
result = calculate_product_loop(my_numbers)

print(f"The list is: {my_numbers}")
print(f"The product of all elements is: {result}") 
# Calculation: 2 * 3 * 5 * 4 = 120