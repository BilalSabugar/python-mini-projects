# count = 0
# for i in range(5):
#     print("Count is:", count)
#     count += 1
# print("Loop finished.")

# while count < 5:
#     print("Count is:", count)
#     count += 1
# print("LOOP finished.")


# if count==5:
#     print("Count reached 5, exiting.")
    
    
# query = {
#         "count": count,
#         "status": "completed",
#         }
# popedQuery = query.pop("status")
# print("Query after pop:", query)
# print("Query after pop:", popedQuery)

# queryWithoutName = ["HI", "Hello", "Hey"]
# print("Query without name:", queryWithoutName)

for i in range(3):
    for j in range(3):
        if i == j:
            break
        print(i,j)
