names = ["rahim", "karim", "salam"]
upper_names = [name.upper() for name in names]
print(upper_names)
words = ["apple", "cat", "banana", "dog"]
long_words = [w for w in words if len(w) > 4]
print(long_words)
nums = [5, -3, 7, -1, 0]
updated = [x if x >= 0 else 0 for x in nums]
print(updated)