# Task:
# Given an integer, n , perform the following conditional actions:
# If n is odd, print Weird
# If n is even and in the inclusive range of 2 to 5, print Not Weird
# If n is even and in the inclusive range of 6 to 20, print Weird
# If n is even and greater than 20, print Not Weird

n = int(input("Enter a whole number: "))


if n % 2 == 1:
    print("Weird")

elif n % 2 == 0 and 2<= n <= 5:
    print("Not Weird")
    
elif 6<= n <=20:
    print("Weird")
    
elif n % 2 == 0 and 20 < n:
    print("Not Weird")
    





# Task:
# Given the meal price (base cost of a meal), 
# tip percent (the percentage of the meal price being added as tip), 
# and tax percent (the percentage of the meal price being added as tax) for a meal, 
# find and print the meal's total cost.

tip_percent = 10
tax_percent = 5
meal_price = int(input("Enter the meal price: "))

meal_total_cost = meal_price +  meal_price*(tip_percent/100) + meal_price*(tax_percent/100)

print(meal_total_cost)