#Take input from user
n = str(input("Enter numbers: "))
#get the length of the input (n)
ln = len(n)
#define a list
list = []

#define a for loop from range 0 to the number of digits user entered(ln)
for i in range (0,ln):
    #define num which is the digit at current position
    num = n[i]
    #use if condition to check odd number
    if int(num)%2 != 0:
        #add the odd number to the list
        list.append(int(n[i]))

#print sum of odd numbers
print(sum(list))