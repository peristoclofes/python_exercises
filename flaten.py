nested = [1, [2, 3], 12, [4, [5, 6]], 7]
# Expected Output: Flattened: [1, 2, 3, 4, 5, 6, 7]
flat = []

for n in nested :
    if isinstance(n, int) == True :
        flat.append(n)
    else :
        for j in n :
            if isinstance(j, int) == True :
                flat.append(j)
            else :
                for x in j :
                    flat.append(x)
        
print(flat)
