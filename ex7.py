n = input("Enter a string: ")
is_palindrome = True  

for i in range(len(n) // 2):
    if n[i] != n[len(n) - 1 - i]:
        is_palindrome = False
        break 

if is_palindrome:
    print("Palindrome")
else:
    print("Not a palindrome")
 