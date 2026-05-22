# Exercise 3: Print characters present at an even index number

original_string = "Pynative"
print("Orginal String is PYnative")
print("Printing only even index chars")

for index, i in enumerate(original_string) :
    if index % 2 == 0 :
        print(str(i))
    else :
        continue
