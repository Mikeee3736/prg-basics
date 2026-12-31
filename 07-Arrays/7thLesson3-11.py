# Create a program that sorts elements of an array containing integer numbers. Apply the Bubble Sort sorting algorithm. Define a function bubblesort(array) that returns the sorted array. Try to sort and print any three arrays.
def bubblesort(array):
    for i in range(len(array)):
        for j in range(1,len(array)):
            if array[j]<array[j-1]:
                    z=array[j]
                    array[j]=array[j-1]
                    array[j-1]=z
    return array

if __name__ == "__main__":
    print(bubblesort([3,5,4,2,1,8,9,45,6887,7]))
    