
def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    piv = arr[0]

    left = [x for x in arr[1:] if x <= piv]
    right = [x for x in arr[1:] if x > piv]

    return quick_sort(left) + [piv] + quick_sort(right)


n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)

print("Original Array:", arr)

arr = quick_sort(arr)

print("Sorted Array:", arr)
