"""
PL1_Ex2: Pizza Order
This programme calculates the pizza price based on size and number of toppings
Sizes and prices: small £7, large £10
Inputs: the size is asked again until it's valid; toppings are typed
one at a time, or done to stop
Pricing rules: 1st topping free, 2nd and 3rd £1 each, 4th-6th £0.80 each
Special cases: capital letters and extra spaces are accepted; 
a topping not on the menu is refused and doesn't count; 
it stops by itself at 6 toppings. 
Output: a confirmation message of total with two decimal places
Limit: the same topping can be entered multiple times and each counts 
"""

# 1. Set the variables (menu/prices)
small_price = 7
large_price = 10
topping_choices = ['cheese', 'pepperoni', 'onions', 'peppers',
                   'mushrooms', 'herbs', 'pineapple',
                   'sweetcorn', 'chicken', 'sausage']
max_toppings = 6
# 1 topping: free; toppings 2 & 3: £1 each; toppings 4-6: £0.80
toppings_2_3_price = 1
toppings_4_6_price = 0.80

# 2. Welcome the customer
welcome = "Thank you for choosing The Pizza Shop!"
print(welcome)

# 3. Ask for small or large pizza, loop repeats till size is valid
while True:
    size = input("Would you like a small or a large pizza? ")
    # Use string methods to replace empty spaces and casefold to ignore cases
    size_output = size.replace(" ", "").casefold()
    if size_output in ('small', 'large'):
        break
    else:
        print("Only small or large sizes available.")

# 4. Ask for toppings (stops when customer types done or selects 6 toppings)
count = 0
# While loop to keep count up to max_toppings (6)
while count < max_toppings:
    # Input goes inside loop so it runs several times
    toppings = input("What toppings would you like on your pizza? ")
    # Replace and casefold to accept any format of "Done"
    toppings_output = toppings.replace(" ", "").casefold()
    # If the user types done, then break loop
    if toppings_output == 'done':
        break
    # If the toppings output is not on the menu, it will print accordingly
    if toppings_output not in topping_choices:
        print("Topping is not on the menu.")
    # If the output is on the menu, it will add to the count
    else:
        count += 1

# 5. Add the total of toppings and size price
total_toppings = 0
# First topping free, 2 & 3 each £1
if count in range(2, 4):
    total_toppings = (count - 1) * toppings_2_3_price
# This branch works out the topping price if the number is 4-6
elif count in range(4, max_toppings + 1):
    # First topping is free;
    # Toppings 2 & 3 cost £2 in total (£1 each), and toppings 4-6 cost £0.80 each
    total_toppings = (2 * toppings_2_3_price) + (count - 3) * toppings_4_6_price
# Add the total toppings to size price with if/else
if size_output == 'small':
    total = total_toppings + small_price
else:
    total = total_toppings + large_price

# 6. Final message using f string to combine text with total variable in 2 decimal places
confirm_order = f'Complete! Thank you for your order, your total is £{total:.2f}'
print(confirm_order)
