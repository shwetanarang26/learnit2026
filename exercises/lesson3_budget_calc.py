# Trip Budget Calculater

# TODO: Set up your variables here
total_budget = 1500  # Total budget for the trip
gas_cost = 600  # Expected cost for gas
food_cost = 300  # Expected cost for food
accommodation_cost = 200  # Expected cost for accommodation
souvenir_cost = 25  # Cost of each souverir

# TODO: Calculate the total expenses
total_expenses = gas_cost + food_cost + accommodation_cost 
print(f"Total Expenses done : {total_expenses}")
# TODO: Calculate the remaining money after expenses
remaining_money = total_budget - total_expenses
print(f"Money left for souvenirs: {remaining_money}")
# TODO: Calculate the number of souvenirs you can buy 
# Hint: Use integer division (//) for this step
souvenir_can_buy = remaining_money // souvenir_cost
# TODO: Print the result
# Hint: Use an f-string to format your output
print(f"You can buy {souvenir_can_buy} souvenirs on your trip")
# Bonus: Calculate and print how much money is left after buying souvenirs

# Hint: Use the modulo operator (%) to get the remainder.
remainder_money = remaining_money % souvenir_cost
print(f"Money_left: {remainder_money}")