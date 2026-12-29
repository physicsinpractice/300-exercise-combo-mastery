# 75. Check Palindrome Number

n = int(input("Enter a positive integer: "))
if n < 1:
    print("Please enter a positive integer.")
else:
    original_number = n
    reversed_number = 0

    while n > 0:
        digit = n % 10
        reversed_number = reversed_number * 10 + digit
        n //= 10

    if original_number == reversed_number:
        print(f"{original_number} is a palindrome number.")
    else:
        print(f"{original_number} is not a palindrome number.")
