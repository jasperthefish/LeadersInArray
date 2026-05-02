# Find leaders in an array. An element is said to be a leader if all elements to its right are less than it.

array = []
leaders = []

array_length = int(input("Enter the length of the array: "))
for i in range(array_length):
    element = int(input("Enter an element: "))
    array.append(element)


for i in range(array_length):
    for j in range(i+1, array_length):
        if array[j] > array[i]:
            break
    else: # the else is outside so that all the elements that do not pass the second loop get added to the new list
        leaders.append(array[i])

print(leaders)