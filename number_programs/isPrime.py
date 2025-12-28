def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    return True

try:
    num = int(input("Enter a number to check if it's prime: "))
    if is_prime(num):
        print(num,"is a prime number.")
    else:
        print(num, "is not a prime number.")
except ValueError:
    print("Please enter a valid integer.")