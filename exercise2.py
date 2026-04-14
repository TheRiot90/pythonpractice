"""
The exercise comes first (with a few extras if you want the extra challenge
or want to spend more time), followed by a discussion. Enjoy!

Ask the user for a number. Depending on whether the number is even or odd,
print out an appropriate message to the user. Hint: how does an even / odd
number react differently when divided by 2?

Extras:

1.  If the number is a multiple of 4, print out a different message.

2.  Ask the user for two numbers: one number to check (call it num) and one number
    to divide by (check). If check divides evenly into num, tell that to the user.
    If not, print a different appropriate message.
"""

num1 = int(input("Give me a number: "))
num2 = int(input("Give me another number to divide the first number: "))

if num1 % num2 == 0:
    print("Your second number divides evenly into your first number!")
elif num1 % 4 == 0:
    print("This number is divisible by 4!")
elif num1 % 2 == 0:
    print("This number is even!")
else:
    print("This number is odd!")
