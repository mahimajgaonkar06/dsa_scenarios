arr=[23, 44, 51, 78, 90, 2, 6, 12]

key=int(input("enter : "))
found=False

for i in arr:
    if i==key:
        print("found it")
        found=True
        break
if found==False:
    print("not found")