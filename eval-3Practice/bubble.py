def bubble_sort(num):
    n=len(num)

    for i in range(n):
        for j in range(0,n-1-i):
            if num[j]>num[j+1]:
                num[j],num[j+1]=num[j+1],num[j]
    return num

num=[23,44,51,78,90,2,6,12]
res=bubble_sort(num)
print("sorted: ",res)