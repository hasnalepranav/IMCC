def shuffleArray(arr: list[int], n: int) -> list[int]:
    result = []

    for i in range(n):
        result.append(arr[i])
        result.append(arr[i + n])

    return result


if __name__ == "__main__":
    arr = [2, 5, 1, 3, 4, 7]
    n = 3
    print(shuffleArray(arr, n))
