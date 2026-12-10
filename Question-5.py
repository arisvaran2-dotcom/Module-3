# Module 3 - Question 5: Filter Words Without the Letter 'e' using Regex

import re

l1 = []
items = ['goal', 'new', 'user', 'sit', 'eat', 'dinner']
for i in items:
    if not re.search(r"e", i):
        l1.append(i)

print("Original list:", items)
print("Words without 'e':", l1)
