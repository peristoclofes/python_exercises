numbers_x = [10, 20, 30, 40, 10]
# output True

numbers_y = [75, 65, 35, 75, 30]
# Output False

def igual(number) :
    if number[0] == number[-1] :
        return True
    else :
        return False

print(igual(numbers_x))
print(igual(numbers_y))
