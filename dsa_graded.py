part = 0
comp = 0

def merge_sort(a):
    global part, comp

    if len(a) > 1:
        mid = len(a) // 2

        left = a[:mid]
        right = a[mid:]

        part += 1

        print("Partition:", left, right)

        merge_sort(left)
        merge_sort(right)

        i = 0
        j = 0
        k = 0

        while i < len(left) and j < len(right):
            comp += 1

            if left[i] < right[j]:
                a[k] = left[i]
                i += 1
            else:
                a[k] = right[j]
                j += 1
            k += 1

        while i < len(left):
            a[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            a[k] = right[j]
            j += 1
            k += 1


a = [28, 17, 44, 5, 10, 81, 11]

print("Original Array:", a)

merge_sort(a)

print("Sorted Array:", a)
print("No. of Partitions:", part)
print("No. of Comparisons:", comp)