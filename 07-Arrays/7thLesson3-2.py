# An array contains natural numbers: 15, 8, 31, 47, 2, 19. Create a program that prints the contents of the array in reverse order. Use any loop statement. Sample result:

# existed array: 15 8 31 47 2 19 
# reverse array: 19 2 47 31 8 15

arr=[15,8,31,47,2,19]
for i in range(len(arr)//2):
    z=arr[i]
    arr[i]=arr[-(i+1)]
    arr[-(i+1)]=z

print(arr)