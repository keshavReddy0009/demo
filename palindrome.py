def is_palindrome_number(n):
    return str(n) == str(n)[::-1]

num = int(input("Enter a number: "))
if is_palindrome_number(num):
    print("It's a palindrome number!")
else:
    print("It's not a palindrome number.")
