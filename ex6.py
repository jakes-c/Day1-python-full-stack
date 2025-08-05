n = input("Enter a string: ")
r_str = ""
for i in range(len(n) - 1, -1, -1):
    r_str += n[i]

if n == r_str:
    print("Palindrome") 
else:
    print("Not a palindrome")
