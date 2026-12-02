# Pizza Order Calculator

A command-line Python program that takes a pizza order and prints the total price. Built with the standard library only.

## What it does
The program asks for a pizza size, then for toppings one at a time, and finally prints the total with two decimal places. Input is forgiving: capital letters and extra spaces are accepted, and the program keeps asking until it gets a valid answer.

## Pricing
- Sizes: small £7, large £10
- 1st topping free, 2nd and 3rd £1 each, 4th to 6th £0.80 each
- The order closes automatically at 6 toppings, or when you type `done`

## How to run
Requires Python 3.
```bash
python pizza_order.py
```

## Example
```
Thank you for choosing The Pizza Shop!
Would you like a small or a large pizza? small
What toppings would you like on your pizza? cheese
What toppings would you like on your pizza? done
Complete! Thank you for your order, your total is £7.00
```

## What it demonstrates
- **Input validation with `while` loops:** the size question repeats until the answer is `small` or `large`.
- **Loop control:** the toppings loop uses a counter and `break`, and stops at 6 toppings or on `done`.
- **String methods:** `replace(" ", "")` and `casefold()` make input case- and space-insensitive.
- **Conditional pricing:** `if`/`elif` branches for the different topping price bands, with prices kept in variables.
- **Formatted output:** an f-string with `:.2f` for currency.

## Known limitations
- The same topping can be entered more than once, and each one counts.
- The ask, clean and casefold steps are repeated in two places and could be one function.

## Possible improvements
- Reject duplicate toppings.
- Move the repeated input-cleaning code into a function.
- Store sizes and prices in a dictionary instead of `if`/`else`.
