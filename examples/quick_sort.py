def quick_sort(num):
    if len(num)<=1:
        return num

    pivot=num[-1]
    left=[]
    right=[]

    for i in num[:-1]:
        if i<=pivot:
            left.append(i)
        else:
            right.append(i)

    return quick_sort(left)+[pivot]+quick_sort(right)

num=[3,2,18,9,22,10,1]

res=quick_sort(num)

print("sorted: ",res)