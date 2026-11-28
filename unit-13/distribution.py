# Simulating even distribution of items among groups

total_items = 50
number_of_groups = 6

# Calculate complete shares
shares = total_items // number_of_groups

# Calculate leftover items
leftovers = total_items % number_of_groups

# Display distribution results
print("Total items:", total_items)
print("Number of groups:", number_of_groups)
print("Items per group:", shares)
print("Leftover items:", leftovers)

# Check whether the total number is even or odd
if total_items % 2 == 0:
    print("The total number of items is even.")
else:
    print("The total number of items is odd.")
