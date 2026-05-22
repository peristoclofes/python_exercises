# Exercise 19. Multi-Tiered Income Tax Calculation
"""Practice Problem: Calculate income tax for a given income based on these rules:

First $10,000: 0% tax
Next $10,000: 10% tax
Remaining income: 20% tax
Exercise Purpose: This exercise introduces “Tax Brackets” logic, a classic example of complex conditional branching.
It shows how to calculate values cumulatively instead of applying a single percentage to the entire amount.

Given Input: income = 45000

Expected Output: Total income tax to pay is 6000"""
print("Tax calculator.")
start = "y"

while start == "y":
    income = float(input("Insert a velue: "))

    if income <= 10000:
        tax = float(0)

    elif income <= 20000:
        tax = float(10)

    else:
        tax = float(20)


    totaltax = (tax/100) * income
    print(f"{tax}% tax")
    print(f"\nTotal tax is {round(totaltax, 2)}")

    start = input("\npress 'y' to start again. ").lower()
