passes=0
comp=0

def bubble_sort(num):
    global passes,comp

    n=len(num)


    for i in range(n):
        passes+=1
        for j in range(0,n-1-i):
            comp+=1
            if num[j]>num[j+1]:
                num[j],num[j+1]=num[j+1],num[j]

    return num

num= [23, 44, 51, 78, 90, 2, 6, 12]
res=bubble_sort(num)
print("sorted",res)
print("passes: ",passes)
print("comparisons: ",comp)
