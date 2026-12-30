def rotateArray(arr: list[int], r: int) -> list[int]:
    if not arr:
        return arr

    r = r % len(arr)
    return arr[-r:] + arr[:-r] if r != 0 else arr


if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5, 6, 7]
    r = 3
    print(rotateArray(arr, r))
