def findunique(arr):
    d={}
    for i in range(len(arr)):
        if arr[i] in d:
            d[arr[i]]+=1
        else:
            d[arr[i]]=1
    for key,value in d.items():
        if value==1:
            return key
arr=[1,2,4,5,2,3,5,2,4,5,1,9,3]
print(findunique(arr))