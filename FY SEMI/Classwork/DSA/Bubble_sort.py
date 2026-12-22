#Q3 (a). Create Bubble_Sort function to sort the given array

def Bubble_Sort(arr):

    n = len(arr)

    for i in range(n):

        for j in range(0, n - i - 1):

            if arr[j] > arr[j + 1]:

                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr

arr = []

n = int(input("Enter number of elements:"))

for i in range(n):
    num = int(input("Enter element:"))
    arr.append(num)

print("Original Array:", arr)

Bubble_Sort(arr)

print("Sorted Array:", arr)