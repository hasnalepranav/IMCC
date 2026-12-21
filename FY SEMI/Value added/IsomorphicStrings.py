def isIsomorphic(s: str, t: str) -> bool:

    # Check whether both strings have equal length
    if len(s) != len(t):
        return False

    # Compare the first occurrence positions of characters
    return [s.find(c) for c in s] == [t.find(c) for c in t]


# Example 1
s = "egg"
t = "add"

print(isIsomorphic(s, t))

# Example 2
s = "foo"
t = "bar"

print(isIsomorphic(s, t))

# Example 3
s = "paper"
t = "title"

print(isIsomorphic(s, t))