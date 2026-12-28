def moveZeroes(nums: list[int]) -> list[int]:
    # Keep non-zero elements in their original order
    non_zero = [value for value in nums if value != 0]
    nums[:] = non_zero + [0] * (len(nums) - len(non_zero))
    return nums


if __name__ == "__main__":
    nums = [0, 1, 0, 3, 12]
    print(moveZeroes(nums))
