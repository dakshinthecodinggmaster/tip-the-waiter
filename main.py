# Let's create a function total_calc() that helps us calculate and print out the total amount paid at a restaurant.
# Given a bill amount and the percentage of the bill amount you decide to pay us a tip (tip_perc ), 
# his function calculates the total amount you should pay.

def total_calc(a,b):
    return a*b/100
a=int(input("How much was the total   "))
b=int(input("What percantage would you like to tip  "))
print(total_calc(a,b))

