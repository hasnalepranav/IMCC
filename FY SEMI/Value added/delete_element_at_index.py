def deleteAtIndex(arr: list[int], P: int) -> list[int]:
    # Shift every element after P one position to the left
    for i in range(P, len(arr) - 1):
        arr[i] = arr[i + 1]

    arr[-1] = 0
    return arr


if __name__ == "__main__":
    arr = [10, 20, 30, 40, 50]
    P = 2
    print(deleteAtIndex(arr, P))
