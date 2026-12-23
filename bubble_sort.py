def Bubble_Sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                # if left element is greater then swap
                arr[j], arr[j+1] = arr[j+1], arr[j]

    return arr

def Binary_Search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        elif key < arr[mid]:
            high = mid - 1
        else:
            low = mid + 1

    return -1


n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)

print("Original Array:", arr)

# Sorting
arr = Bubble_Sort(arr)

print("Sorted Array:", arr)

# Searching an element
key = int(input("Enter element to search: "))

result = Binary_Search(arr, key)

if result != -1:
    print("Element found at position:", result+1)
else:
    print("Element not found")
