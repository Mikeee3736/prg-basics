# Define a function compare(array1, array2) that returns True if both arrays are the same or False otherwise. Two arrays are the same if they have the same number of elements and values of elements in cells of arrays with the same index are equal. Then create a program and try to compare the following arrays:
def compare(array1, array2):
    compare= False
    if len(array1)==len(array2):
        compare= True
        for i in range(len(array1)):
            if array1[i]!=array2[i]:
                compare= False
                break
    return compare