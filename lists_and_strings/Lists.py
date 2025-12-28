List1 = [1, 2, 3, 4, 5]
List2=List1
List3 = ['a', 'b', 'c', 'd', 'e','f', 'h', 'i', 'j', 'k', 'l','m']
List5 = [3,1,5,6,3,4,5,2,3,1,4,5,6,3,2,1]

#Modifying List2 and observing effects on List1
print("List1:", List1)
print("List2:", List2)
List2.append(6)
print("After appending 6 to List2")
print("List1:", List1)
print("List2:", List2)

#Printing List and its slicing
print("List3",List3[0::2])

#Reverse of List3
print("Reverse of List3:", List3[::-1])

#Length of List3
print("Length of List3:", len(List3))

#Popping last element from List2
List2.pop()
print("After popping last element from List2",List2)

#Removing item from specific index in List2
List2.pop(4)
print("popping index element from List2",List2)

#Removing specific element from List2
List2.remove(3)
print("After removing element '3' from List2: ",List2)

#Inserting element at specific index in List2
List2.insert(0, 10)
print("After inserting '10' at index 2 in List2: ",List2)

#Sorting List2
List2.sort()
print("After sorting List2: ",List2)

#Sorting List2 in descending order
List2.sort(reverse=True)
print("After sorting List2 in descending order: ",List2)

print(List2.sort())  # This will print None because sort() modifies the list in place and returns None

#List comprehension to create a list of squares
List4 = [i**2 for i in range(1,6)]
print("List4 with squares of numbers from 1 to 5:", List4)

#mode with frequency using for loop without using functions or methods
for i in List5:
    freq = 0
    for j in List5:
        if i == j:
            freq += 1
print(max(List5, key = lambda x: List5.count(x)), "is the mode with frequency", freq+1)