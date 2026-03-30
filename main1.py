binary = input("Enter a number:")
rev = ""
for i in binary:
    rev = i + rev
print(f"Reversed number is {rev}.")