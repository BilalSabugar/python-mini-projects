#define a function is_prime and pass a value "n" to it
def is_prime(n):
    #for loop for checking prime number
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            #if it is not a prime number return false
            return False
        else:
            #if it is a prime number return false
            return True
#take input from user
num = int(input("Enter a number: "))
#call the function with if condition if returned true then prime else not a prime
if is_prime(num):
    print("Yes! The number is prime")
else:
    print("No! The number is not prime")