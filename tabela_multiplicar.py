# Exercise 13: Print multiplication table from 1 to 10

for i in range(1, 11) :
    for x in range(1, 11) :
        print(i * x, end=" ")
    print("\t")
    i += 1
