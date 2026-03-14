
def add_and_multiply(numbers):
    multiplied_numbers = []
    for number in numbers:
        multiplied_numbers.append(number * 3)
    return multiplied_numbers

# Example usage:
my_list = [1, 2, 3, 4, 5]
print(f"Original list: {my_list}")

# You can 'add' to the list using append or extend before calling the function
my_list.append(6)
my_list.extend([7, 8])
print(f"List after adding elements: {my_list}")

result = add_and_multiply(my_list)
print(f"List after multiplying by 3: {result}")
