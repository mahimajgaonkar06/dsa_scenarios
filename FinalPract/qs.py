part=0
comp=0

def quick_sort(num):
    global part,comp

    if len(num)<=1:
        return num
    pivot=num[-1]
    left=[]
    right=[]

    part+=1

    for i in num[:-1]:
        comp+=1
        if i<pivot:
            left.append(i)
        else:
            right.append(i)

    return quick_sort(left)+[pivot]+quick_sort(right)


# num=[]
# n=int(input("enter num of elements : "))
# for i in range(n):
#     val=int(input("enter elements: "))
#     num.append(val)

# res=quick_sort(num)
# print("sorted: ",res)
# print("partitions: ",part)
# print("comparisons: ",comp)

while True:
    print("========choices========")
    print("1. enter elem")
    print("2.display sorted")
    print("3.display partitions and comparison")
    print("4.exit")

    x=int(input("enter choice number"))

    if x==1:
        num=[]
        n=int(input("number of elem: "))
        for i in range(n):
            val=int(input("enter elements: "))
            num.append(val)

        res=quick_sort(num)


    elif x==2:
        print("sorted list: ",res)

    elif x==3:
        print("partitions: ",part)
        print("comparisons: ",comp)

    elif x==4:
        print("exiting...")
        break
    else:
        print("invalid choice")

