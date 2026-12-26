def anagram(n1: int, n2: int) -> bool:
    # Compare the digits after sorting them
    return sorted(str(n1)) == sorted(str(n2))


if __name__ == "__main__":
    n1 = 1221
    n2 = 1212
    print("Are anagrams?", anagram(n1, n2))
