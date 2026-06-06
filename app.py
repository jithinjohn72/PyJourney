x = int(input("Enter a number: "))
y = str(x)
z = y[::-1]



print(z)
print(y)
if(z == y):
    print("Palindrome")
else:
    print("Not Plaindrome")