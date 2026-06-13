
# problem 1: print 1 to 20 using lopp

for number in range(1,21):
    print(number)
    
    
    
    # problem 2: print only the even number form 1-20
    
for number in range(1,21):
    if number % 2 == 0:
        print(number)
        
        
        
    # probelm 3: print only the odd number from 5-100
        
for number in range(5,101):
    if number % 2 == 1:
        print(number)
        
        
#problem 4: print the multiplacatipn table of 5

for i in range(1,11):
    print(f"5 x {i} = {5*i}")
    
# Task:
# 1. Print the first 10 natural numbers using a loop.
# 2. Print the first 10 odd numbers using a loop.
# 3. Print the first 20 even numbers using a loop.
# 4. Print the multiplication table of 7
# 5. Print the multiplication table of 11

for number in range(1,11):
    print(number)

for number in range(1,11):
    if number % 2 == 1:
        print(number)

for number in range(1,21):
    if number % 2 == 0:
        print(number)

for i in range(1,11):
    print(f"7 x {i} = {7*i}")
    
for i in range(1,11):
    print(f"11 x {i} = {11*i}")