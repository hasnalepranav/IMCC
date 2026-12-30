def duplicateZeros(arr: list[int]) -> list[int]:
    n = len(arr)
    result = []

    for value in arr:
        result.append(value)
        if value == 0:
            result.append(0)

    # Keep the original array length
    arr[:] = result[:n]
    return arr


if __name__ == "__main__":
    arr = [1, 0, 2, 3, 0, 4, 5, 0]
    print(duplicateZeros(arr))
