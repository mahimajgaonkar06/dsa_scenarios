part = 0
swaps = 0
comp = 0

def quick_sort(arr):
    global part, swaps, comp

    if len(arr) <= 1:
        return arr

    piv = arr[0]

    part += 1

    left = []
    right = []

    for x in arr[1:]:
        comp += 1

        if x <= piv:
            left.append(x)
            swaps += 1
        else:
            right.append(x)
            swaps += 1

    print("Pivot:", piv)
    print("Left:", left)
    print("Right:", right)

    return quick_sort(left) + [piv] + quick_sort(right)


n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)

print("Original Array:", arr)

arr = quick_sort(arr)

print("Sorted Array:", arr)
print("No. of Partitions:", part)
print("No. of Swaps:", swaps)
print("No. of Comparisons:", comp)