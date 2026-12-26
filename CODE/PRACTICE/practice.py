# def stats(nums):
#     return min(nums), max(nums), sum(nums) / len(nums)

# result = stats([2, 4, 6])
# print(result, type(result))     # (2, 6, 4.0) <class 'tuple'>

# low, high, avg = stats([2, 4, 6])   # unpacking
# print(low, high, avg)               # 2 6 4.0

# def area(width, height):
#     """Return the area of a rectangle.

#     Args:
#         width: Width of the rectangle.
#         height: Height of the rectangle.

#     Returns:
#         The area as a number.
#     """
#     return width * height

# print(area.__doc__)     # prints the text above
# help(area)              # shows a formatted help page



# def add(item, bucket=None):
#     if bucket is None:
#         bucket = []         # a NEW list on every call
#     bucket.append(item)
#     return bucket

# print(add(1))   # [1]
# print(add(2))   # [2]


# people = [
#     {"name": "Asha", "age": 30, "city": "Pune"},
#     {"name": "Ravi", "age": 25, "city": "Mumbai"},
#     {"name": "Meera", "age": 35, "city": "Mumbai"},
# ]

# by_age = sorted(people, key=lambda p: p["age"])
# print([p["name"] for p in by_age])              # ['Ravi', 'Asha', 'Meera']

# oldest = max(people, key=lambda p: p["age"])
# print(oldest["name"], oldest["age"])                           # Meera

# # Sort by city, then by age descending (the key returns a tuple)
# result = sorted(people, key=lambda p: (p["city"], -p["age"]))
# print([p["name"] for p in result])              # ['Meera', 'Ravi', 'Asha']

def add(a: int, b: int) -> int:     # -> int is the return type
    return a + b

print(add(2, 3))         # 5
print(add("a", "b"))     # ab  (runs anyway, but a checker reports an error)