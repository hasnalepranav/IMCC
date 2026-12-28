def insertZeroAfterEveryElement(arr: list[int]) -> list[int]:
    n = len(arr)
    result = []

    for value in arr:
        result.append(value)
        result.append(0)

    # Keep the original array length
    arr[:] = result[:n]
    return arr


if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5, 6]
    print(insertZeroAfterEveryElement(arr))
