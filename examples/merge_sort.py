def merger_sort(num):
    if len(num)<=1:
        return num  
    mid=len(num)//2
    left=merger_sort(num[:mid])
    right=merger_sort(num[mid:])

    result=[]
    i=0
    j=0

    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1

    result.extend(left[i:])
    result.extend(right[j:])

    return result

num=[34,22,19,78,3,56,12]
result=merger_sort(num)
print("sorted: ",result)