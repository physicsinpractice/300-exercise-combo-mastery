# 80. Print All Prime Numbers Within a Range

start = int(input("Enter the start of the range: "))
end = int(input("Enter the end of the range: "))
if start < 1 or end < 1:
    print("Please enter positive integers for the range.")
else:
    prime_numbers = []
    for num in range(start, end + 1):
        if num > 1:
            is_prime = True
            for i in range(2, int(num**0.5) + 1):
                if num % i == 0:
                    is_prime = False
                    break
            if is_prime:
                prime_numbers.append(num)
    print(f"The prime numbers between {start} and {end} are: {prime_numbers}")