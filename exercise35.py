"""
Exercise 36. Capitalize First Letter (Title Case)
Practice Problem: Write a program to capitalize the first letter of each word in a given string without using the built-in .title() method.

Exercise Purpose: In this exercise, you will learn about “Tokenization” and “String Re-assembly.” You will split a sentence into words, change them, and then put the sentence back together. This helps you practice working with complex data structures.

Given Input: text = "hello world from python"

Expected Output: Hello World From Python
"""
text = "hello world from python"
list_text = []
x = ""

for i in text:
    if i != " ":
        x += i
    else:
        list_text.append(x)
        x = ""

print(list_text)
