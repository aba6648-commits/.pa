''' Name: Armaghan Azad
 PSU Email: aba6648@psu.edu
 Course: CMPSC 131
 Assignment: Problem Set 1
 Collaboration: I worked alone on this assignment'''

# Constants
SPEED = 65   # miles per hour
DAYS = 5
TRIPS_PER_DAY = 2

# Get user input
miles_one_way = float(input("Number of miles for one-way trip: "))

# Calculate totals
total_miles = miles_one_way * TRIPS_PER_DAY * DAYS
total_hours = total_miles / SPEED

# Display results
print("Miles driven in a week is " + str(total_miles))
print("Hours spent in the car is " + str(total_hours))
