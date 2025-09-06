''' Name: Armaghan Azad
 PSU Email: aba6648@psu.edu
 Course: CMPSC 131
 Assignment: Problem Set 1
 Collaboration: I worked alone on this assignment'''

# Get user input
num_cookies = int(input("Enter cookie amount: "))
num_apples = int(input("Enter apple amount: "))
num_noodles = int(input("Enter noodle amount: "))

# Display pantry items
print("I have " + str(num_cookies) + " cookies in my pantry")
print("I have " + str(num_apples) + " apples in my pantry")
print("I have " + str(num_noodles) + " noodles in my pantry")

# Display total
total_items = num_cookies + num_apples + num_noodles
print("I have a total of " + str(total_items) + " items")
