
# Swapping two values

a = 5
b = 10

# before swapping

print(f"Before swapping, a: {a} and b: {b}")


# Now swap these values

temp = a
a = b
b = temp

# after swapping

print(f"After swapping, a: {a} and b: {b}")




# Another technique for swapping
a = 5
b = 10

total = a + b

a = total - a
b = total - b

print(f"After swapping, a: {a} and b: {b}")




# Find the runner up score from the given list of scores
# Given the participants' score sheet for your University Sports Day,
# you are required to find the runner-up score. 
# You are given  scores. 
# Store them in a list 
# And find the score of the runner-up.


scores = [2,3,6,5,1]

sorted_scores = sorted(scores, reverse=True)

print(sorted_scores)

runner_up_score = sorted_scores[1]

print(f"Runner up score is: {runner_up_score}")

# Homework 1
# Create two variables x and y.
# Print their values before swapping.
# Swap the values using a temporary variable.
# Print the values after swapping.

x = 15
y = 25

print(f"Before swapping, x: {x} and y: {y}")

temp = x
x = y
y = temp

print(f"After swapping, x: {x} and y: {y}")

# Homework 2
# Create two variables p and q.
# Print their values before swapping.
# Swap the values WITHOUT using a temporary variable.
# Print the values after swapping.

p = 15
q = 25

print(f"Before swapping, p: {p} and q: {q}")

total = p + q

p = total - p
q = total - q

print(f"After swapping, p: {p} and q: {q}")

# Homework 3
# Given a list of numbers:
# numbers = [12, 45, 23, 67, 89, 34, 90, 11]
# Find and print:
# 1. The highest number
# 2. The 2nd highest number

numbers = [12, 45, 23, 67, 89, 34, 90, 11]

sorted_numbers = sorted(numbers, reverse=True)

print(sorted_numbers)

highest_number = sorted_numbers[0]
second_highest_number = sorted_numbers[1]

print(f"Highest number is: {highest_number}")
print(f"2nd higest number is: {second_highest_number}")