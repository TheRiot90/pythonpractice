"""
Create a program that asks the user to enter their name and their age.
Print out a message addressed to them that tells them the year that they will turn 100 years old.
Note: for this exercise, the expectation is that you explicitly write out the year (and therefore be out of date the next year). If you want to do this in a generic way, see exercise 39.

Extras:

Add on to the previous program by asking the user for another number and
printing out that many copies of the previous message. (Hint: order of operations exists in Python)

Print out that many copies of the previous message on separate lines.
(Hint: the string "\n is the same as pressing the ENTER button)
"""

name = input("What is your name? ")
age = 100 - int(input("How old are you? ")) + 2026
user_num = int(input("Give me another number: "))


print(user_num * f"Hello, {name}. You will turn 100 years old {age}!\n")
