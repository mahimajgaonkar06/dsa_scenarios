def merge_sort(num):
    if len(num)<=1:
        return num
    mid=len(num)//2
    left=merge_sort(num[:mid])
    right=merge_sort(num[mid:])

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

    while i<len(left):
        result.append(left[i])
        i+=1
    while j<len(right):
        result.append(right[j])
        j+=1
    
    return result


num=[34,2,12,55,45,33,78,97,4,16,19]
result=merge_sort(num)
print("sorted: ",result)