# Module 3 - Question 4: Remove the Nth Index Character from a String

def remove(s, n):
    a = ""
    for i in range(len(s)):
        if i != n:
            a = a + s[i]
    return a

s = input("Enter a string: ")
n = int(input("Enter the index to remove: "))
print("String after removing index", n, "=", remove(s, n))
