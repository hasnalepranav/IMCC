#Q2. Write a program to accept array elements from the user and perform Quick Sort

def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[-1]

    left = []
    right = []

    for i in arr[:-1]:
        if i < pivot:
            left.append(i)
        else:
            right.append(i)

    return quick_sort(left) + [pivot] + quick_sort(right)

arr = []

n = int(input("Enter the number of elements:"))

for i in range(n):
    num = int(input("Enter element:"))
    arr.append(num)

print("Original Array:", arr)

arr = quick_sort(arr)

print("Sorted Array:", arr)