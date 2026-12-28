def deleteAllOccurrences(arr: list[int], X: int) -> list[int]:
    n = len(arr)
    remaining = [value for value in arr if value != X]

    # Fill the remaining positions with zero
    arr[:] = remaining + [0] * (n - len(remaining))
    return arr


if __name__ == "__main__":
    arr = [10, 20, 10, 30, 10, 40]
    X = 10
    print(deleteAllOccurrences(arr, X))
