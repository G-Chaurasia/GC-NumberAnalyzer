def analyze_numbers(numbers):
    total = sum(numbers)       # Adds all numbers in the list
    minimum = min(numbers)     # Finds the smallest number
    return total, minimum

numbers = [8, 20, 25, 10, 7]
sum_result, min_result = analyze_numbers(numbers)
print("Sum:", sum_result)
print("Minimum:", min_result)
