################   1. Sum of Elements 

#### Write a function to calculate the sum of all elements in a list of integers

def sum_el(input_list):
    total = 0
    for num in input_list:
        total += num
    return total
input_list=list(map(int,input("Enter the elements of the list separated by space: ").split()))
print("Sum of elements:", sum_el(input_list))


####### Average of Elements
### Write a function to calculate the average value of a list of integers.

def average_of_el(input_list):
    total = sum(input_list)
    average=total/len(input_list)
    return average
list1=list(map(int,input("Enter the elements of the list separated by space: ").split()))
print("Average of elements:", average_of_el(list1))


# 3. Find Index of an Element
# Write a program to find the index of a given element in a list. If the element is not found, print an appropriate message.


def find_index(input_list):
    element = int(input("Enter number to find in the list: "))
    try:
        location = input_list.index(element)
        return location
    except ValueError:
        return "Element not found"
list1=list(map(int,input("Enter the elements of the list separated by space: ").split()))
print("Index of the element:", find_index(list1))



# 4. Check Element Presence 
# Write a function to check whether a list contains a specific value.

def check_element(input_list):
    element=int(input("Enter number to check in the list: "))
    if element in input_list:
        return True
    else:
        return False
list1=list(map(int,input("Enter the elements of the list separated by space: ").split()))
print("Element presence:", check_element(list1))


# 5. Remove an Element 
# Write a function to remove a specific element from a list.


def remove_element(input_list):
    element = int(input("Enter number to remove from the list: "))
    if element in input_list:
        input_list.remove(element)
        return input_list
    else:
        return "Element not found"
list1 = list(map(int,input("Enter the elements of the list separated by space: ").split()))
print(remove_element(list1))


# 6. Copy a List 
# Write a function to copy elements from one list to another.

def copy_list(input_list):
    copy_list=input_list.copy()
    return copy_list
list1=list(map(int,input("Enter the elements of the list separated by space: ").split()))
print(copy_list(list1))




# 7. Insert Element at Position 
# Write a function to insert an element at a specific index in a list.

def insert_element(input_list):
    element = int(input("Enter number to insert in the list: "))
    position = int(input("Enter position to insert the element: "))
    input_list.insert(position, element)
    return input_list
list1=list(map(int,input("Enter the elements of the list separated by space: ").split()))
print(insert_element(list1))


# 8. Find Minimum and Maximum 
# Write a function to find the minimum and maximum values in a list.

def find_min_max(input_list):
    min_val = min(input_list)
    max_val = max(input_list)
    return min_val, max_val
list1=list(map(int,input("Enter the elements of the list separated by space: ").split()))
min_val, max_val = find_min_max(list1)
print("Minimum value:", min_val)
print("Maximum value:", max_val)


# 9. Reverse a List 
# Write a function to reverse a list.

def reverse_list(input_list):
    new = input_list[::-1]
    return new
list1=list(map(int,input("Enter the elements of the list separated by space: ").split()))
print(reverse_list(list1))


# 10. Find Duplicate Elements 
# Write a function to identify duplicate values in a list. 

def duplicate_elements(input_list):
    seen = set()
    duplicates=set()
    for num in input_list:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)
    return duplicates
list1=list(map(int,input("Enter the elements of the list separated by space: ").split()))
print(duplicate_elements(list1))


# 11. Count Even and Odd Numbers 
# Write a function to count: 
# • Number of even numbers 
# • Number of odd numbers 

def count_even_odd(input_list):
    even_count = 0
    odd_count = 0
    for num in input_list:
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
    return even_count, odd_count
list1=list(map(int,input("Enter the elements of the list separated by space: ").split()))
even_count,odd_count = count_even_odd(list1)
print("Number of even numbers:", even_count)
print("Number of odd numbers:", odd_count)



# 12. Common Elements Between Two Lists 
# Write a program to find common elements between two lists. 

def common_elements(input1,input2):
    common = set(input1) & set(input2)
    return common
list1 = list(map(int,input("Enter the elements of the first list separated by space: ").split()))
list2 = list(map(int,input("Enter the elements of the second list separated by space: ").split()))
print("Common elements:", common_elements(list1, list2))


# 13. Remove Duplicates 
# Write a function to remove duplicate elements and return a new list. 

def remove_duplicates(input_list):
    seen = ()
    unique_list=[]
    for num in input_list:
        if num not in seen:
            unique_list.append(num)
            seen.add(num)
    return unique_list
list1 = list(map(int,input("Enter the elements of the list separated by space: ").split()))
print(remove_duplicates(list1))


# 14. Second Largest Element 
# Write a function to find the second largest number in a list. 

def second_largest(input_list):
    input_list.sort(reverse=True)
    return input_list[1]
list1 = list(map(int,input("Enter the elements of the list separated by space: ").split()))
print(second_largest(list1))


# 15. Difference Between Max and Min 
# Write a function to return the difference between the largest and smallest elements.

def max_min_difference(input_list):
    max_val = max(input_list)
    min_val = min(input_list)
    return max_val - min_val
list1 = list(map(int,input("Enter the elements of the list separated by space: ").split()))
print(max_min_difference(list1))

# 16. Check for Specific Elements 
# Write a function to verify whether the list contains both values 12 and 23.

def check_specific_elements(input_list):
    return 12 in input_list and 23 in input_list
list1 = list(map(int,input("Enter the elements of the list separated by space: ").split()))
print(check_specific_elements(list1))

# 17. Unique Elements Only 
# Write a program to return a list containing only unique elements (no duplicates allowed).

def unique_elements(input_list):
    seen = set()
    unique_list = []
    for num in input_list:
        if num not in seen:
            unique_list.append(num)
            seen.add(num)
    return unique_list
list1 = list(map(int,input("Enter the elements of the list separated by space: ").split()))
print(unique_elements(list1))


# 18. Frequency Count 
# Write a program to count the frequency of each element in the list. 

def frequency_count(input_list):
    freq = {}
    for num in input_list:
        freq[num] = freq.get(num, 0) + 1
    return freq
list1 = list(map(int,input("Enter the elements of the list separated by space: ").split()))
print(frequency_count(list1))


# 19. List Sorting Without Built-in Functions 
# Sort a list without using sort() or sorted().

def bubble_sort(input_list):
    n = len(input_list)
    for i in range(n):
        for j in range(0, n-i-1):
            if input_list[j] > input_list[j+1]:
                input_list[j], input_list[j+1] = input_list[j+1], input_list[j]
    return input_list
list1 = list(map(int,input("Enter the elements of the list separated by space: ").split()))
print(bubble_sort(list1))

# 20. Merge Two Lists Without Duplicates 
# Merge two lists and ensure the final list contains no duplicate elements. 

def merged_list(input1, input2):
    merged = list(set(input1 + input2))
    return merged
list1 = list(map(int,input("Enter the elements of the first list separated by space: ").split()))
list2 = list(map(int,input("Enter the elements of the second list separated by space: ").split()))
print(merged_list(list1, list2))