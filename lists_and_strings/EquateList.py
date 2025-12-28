#Objective: Check same elements in two lists irrespective of order
def equate_lists(list1, list2):
    if len(list1) != len(list2):
        return False
    sorted_list1 = sorted(list1)
    sorted_list2 = sorted(list2)
    for i in range(len(sorted_list1)):
        if sorted_list1[i] != sorted_list2[i]:
            return False
    return True

list_a = [1, 2, 3, 4, 5]
list_b = [1, 2, 3, 4, 5]
list_c = [1, 2, 3, 4, 6]
list_d = [3, 2, 1, 5, 4]

print("List A and List B are equal: ", equate_lists(list_a, list_b))
print("List A and List C are equal: ", equate_lists(list_a, list_c))
print("List A and List C are equal: ", equate_lists(list_a, list_d))