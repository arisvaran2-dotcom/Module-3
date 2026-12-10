# Module-3
# 🧹 Strings-Remove Nth Index Character from a String

## 🎯 Aim
To write a Python program that accepts a string and removes the character at a specified index.

## 🧠 Algorithm
1. Define a function named `remove` that takes the input string as an argument.
2. Read the index `n` from the user input.
3. Initialize an empty string `a` to store the new string.
4. Iterate over each index of the string using a `for` loop.
5. Check if the current index `i` is not equal to `n`.
6. If `i != n`, append the character at index `i` to string `a`.
7. After the loop, return the modified string `a`.
8. Print the final result.

## 💻 Program

```python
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
```

## Output

```text
Enter a string: programming
Enter the index to remove: 3
String after removing index 3 = proramming
```

![Output Screenshot](Screenshots/Question-4.png)

## Result
