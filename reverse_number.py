#Exercise 11: Get each digit from a number in the reverse order.

number = 7536


numberlist = []
for n in str(number):
    numberlist.append(n)


output = []
i = len(numberlist)-1

while i >= 0 :
    output.append(numberlist[i])
    i -= 1

result = [" ".join(output)]
print(result)
# Output 6 3 5 7
