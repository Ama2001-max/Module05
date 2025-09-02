num = int(input("Enter an integer: "))

if num <= 1:
    print(f"{num} is not a prime number.")
else:
    # Assume prime until proven otherwise
    is_prime = True

    # Check divisibility
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break

    # Print result
    if is_prime:
        print(f"{num} is a prime number.")
    else:
        print(f"{num} is not a prime number.")