#Objective: Find the index of the minimum element in a list

def find_min_index(lst):
    min_index = 0
    for i in range(1, len(lst)):
        if lst[i] < lst[min_index]:
            min_index = i
    return min_index

numbers = [34, 15, 88, 2, 19]
index = find_min_index(numbers)
print("The index of the minimum element is: ", index) 