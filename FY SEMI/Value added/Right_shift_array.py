def rightShift(arr: list[int], K: int) -> list[int]:
    n = len(arr)
    if K >= n:
        return [0] * n
    return [0] * K + arr[:n - K]


if __name__ == "__main__":
    arr = [10, 20, 30, 40, 50]
    K = 2
    print(rightShift(arr, K))
