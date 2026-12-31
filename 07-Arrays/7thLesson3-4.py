# An array contains numbers: -15, 8, -31, 47, -2, 19. Create a program that finds and prints the maximum and minimum number. Do not use available functions.

def f(arr):
    min=arr[0]
    max=arr[0]
    for i in range(1,len(arr)):
        if min>arr[i]:
            min=arr[i]
        if max<arr[i]:
            max=arr[i]
    return min, max