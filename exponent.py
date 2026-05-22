#Exercise 15: Get an int value of base raises to the power of exponent

base = int(input('base = '))
exponent = int(input('exponent = '))
potent = base ** exponent

print('\n' + str(base) + ' raises the power of ' + str(exponent) + ' is: ' + str(potent))

print('(', end='')
for i in range(exponent) :
    if i != exponent-1 :
        print(str(base) + ' *', end=' ')
    else :
        print(str(base) + ' = ' + str(potent) + ')', end='\n')
