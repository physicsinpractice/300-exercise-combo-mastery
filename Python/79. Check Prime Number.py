# 79. Check Prime Number

n = int(input("Enter a positive integer: "))
if n < 1:
    print("Please enter a positive integer.")
else:
    if n == 1:
        print(f"{n} is not a prime number.")
    else:
        is_prime = True
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                is_prime = False
                break
        if is_prime:
            print(f"{n} is a prime number.")
        else:
            print(f"{n} is not a prime number.")