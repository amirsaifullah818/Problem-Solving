# Homework Task 1:
# Given an integer n,
# If n is positive, print "Positive"
# If n is negative, print "Negative"
# Otherwise, print "Zero"

n = int(input("Enter a number: "))

if n > 0:
    print("Positive")

elif n < 0:
    print("Negative")

else:
    print("Zero")


# Homework Task 2:
# Given a student's marks,
# If marks are 80 or above, print "A+"
# If marks are between 70 and 79, print "A"
# If marks are between 60 and 69, print "A-"
# Otherwise, print "Needs Improvement"

marks = int(input("Enter your marks: "))

if marks >= 80:
    print("A+")

elif 70 <= marks <= 79:
    print("A")

elif 60 <= marks <= 69:
    print("A-")

else:
    print("Needs Improvement")


# Homework Task 3:
# Given a number,
# Check whether the number is divisible by 3 and 5.
# If divisible by both, print "FizzBuzz"
# If only divisible by 3, print "Fizz"
# If only divisible by 5, print "Buzz"
# Otherwise, print "Not Divisible"

number = int(input("Enter a number: "))

if number % 3 == 0 and number % 5 == 0:
    print("FizzBuzz")

elif number % 3 == 0:
    print("Fizz")

elif number % 5 == 0:
    print("Buzz")

else:
    print("Not Divisible")


# Homework Task 4:
# Given the price of a product and discount percent,
# Also given the tax percent
# Calculate the final price after discount and everything
# and print the final amount.

price = int(input("Enter the product price: "))

discount_percent = int(input("Enter discount percent: "))

tax_percent = int(input("Enter tax percent: "))

discount_amount = price * (discount_percent / 100)

price_after_discount = price - discount_amount

final_price = price_after_discount + price_after_discount * (tax_percent / 100)

print(final_price) 