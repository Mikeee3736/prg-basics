def second_largest(arr):
    largest=arr[0]
    second_largest=arr[0]
    for i in range(len(arr)):
        if arr[i]>largest:
            largest= arr[i]
    for j in range(len(arr)):
        if arr[j]>second_largest and arr[j]<largest:
            second_largest= arr[j]
    return second_largest
arr= [7,3,8,5,2]
print(f"Numbers: {arr}")
print("Second largest number: ", second_largest(arr))
def median(arr):#before we find median we should order the list
    for i in range(len(arr)):
        for j in range(1,len(arr)):
            if arr[j]<arr[j-1]:
                z=arr[j-1]
                arr[j-1]=arr[j]
                arr[j]=z
    median= len(arr)//2
    return arr[median]
print("Median:", median(arr))
def min_and_max(arr):
    min=arr[0]
    max=arr[0]
    for i in range(len(arr)):
        if arr[i]<min:
            min=arr[i]
        if arr[i]>max:
            max=arr[i]
    return min, max
print("Smallest and largest numbers: ", min_and_max(arr))
arr=[7,3,8,5,2]
def string(arr):
    text=""
    for i in arr:
        text= text+ str(i)+"-"
    
    return text[0:-1]
print("Numbers as a string: ", string(arr))