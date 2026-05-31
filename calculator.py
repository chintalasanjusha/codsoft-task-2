
print("Enter n1 number: ")
n1 = int(input())
print("Enter n2 number: ")
n2 = int(input())
print("Select operation:")
print("1. +")
print("2. -")
print("3. *")
print("4. /")
print("Enter choice (1 or 2or 3 or 4): ")
s = input()
if (s  == '1'):
    print("res:", n1 + n2)

elif (s == '2'):
    print("res:", n1 - n2)

elif (s  == '3'):
    print("res:", n1 * n2)

elif (s  == '4'):
    if (n2 != 0):
        print("res:", n1 / n2)
    else:
        print(" number Cannot divide by zero")

else:
    print("Invalid ")
