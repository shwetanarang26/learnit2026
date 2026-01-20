# Split the bill program

# Step 1: Set up our vriables
total_bill = 128# 1Your code here
number_of_friends = 5 # Your code here
tip_amount = .15
total_with_tip = total_bill + tip_amount
# Step 2: Calculate the individual share
individual_share = total_with_tip / number_of_friends# Your code here
rounded_share = round(individual_share, 2)

# Step 3: Display the results
print(f"Original bill: ${total_bill}")
print(f"Tip amount (15%): ${tip_amount}")
print(f"Total bill with tip: ${total_with_tip}")
print(f"Number of friends: {number_of_friends}")
print(f"Each person should pay: ${rounded_share}")

# Bonus challenge
# 1. Include a 15% tip in the total bill before splitting.
# 2. Round the individual share to two decimal places ( hint: look up the round() function)