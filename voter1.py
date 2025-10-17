# Program to check voter eligibility

# Taking age input from the user
age = int(input("Enter your age: "))

# Checking eligibility
if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote yet.")