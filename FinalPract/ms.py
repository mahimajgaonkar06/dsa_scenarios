part=0
comp=0

def merge_sort(num):
    global part,comp

    if len(num)<=1:
        return num

    mid=len(num)//2
    part+=1

    left=merge_sort(num[:mid])
    right=merge_sort(num[mid:])
    result=[]
    i=0
    j=0

    while i<len(left) and j<len(right):
        comp+=1
        if left[i]<right[j]:
            result.append(left[i])
            i+=1

        else:
            result.append(right[j])
            j+=1

    while i<len(left):
        result.append(left[i])
        i+=1

    while j<len(right):
        result.append(right[j])
        j+=1

    return result

num=[34,22,19,78,3,56,12]
result=merge_sort(num)
print("sorted: ",result)