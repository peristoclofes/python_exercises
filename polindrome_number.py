# Write a Python code to check if the given number is a palindrome. A palindrome number reads the same forwards and backward. For example, 545 is a palindrome number.

x = list(input("Write a number: "))
y = []
i = len(x)-1
while i >= 0 :
    y.append(x[i])
    i -= 1
    
print("Original number: " + str(x))

if y == x :
    print('Yes. given number is palindrome number')
else :
    print('No. given number is not palindrome number')
