dict_a = {'a': 10, 'b': 20}
dict_b = {'b': 5, 'c': 15}

dix = dict_a.copy()

for key, value in dict_b.items() :
    if key in dict_a :
        dix[key] += value
    else :
        dix[key] = value

print(dix)
