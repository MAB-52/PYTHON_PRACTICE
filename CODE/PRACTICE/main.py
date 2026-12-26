# x = 10          # x refers to an int
# print(type(x))  # <class 'int'>

# x = "hello"     # now x refers to a str
# print(type(x))  # <class 'str'>

# x = [1, 2, 3]   # now a list
# print(type(x))  # <class 'list'>

# #===================================

# def double(value):
#     return value * 2

# print(double(5))       # 10
# print(double("ab"))    # abab
# print(double([1, 2]))  # [1, 2, 1, 2]

# #====================================

# result = None
# print(result)         # None
# print(type(result))   # <class 'NoneType'>

# # Use "is" to check for None, not ==
# if result is None:
#     print("No result yet")

# # None is NOT the same as 0, "", or False
# print(None == 0)      # False
# print(None == "")     # False
# print(None == False)  # False

# # But it is "falsy"
# if not None:
#     print("None is falsy")

# ====================================

# def say_hi():
#     print("Hiii")

# x = say_hi()
# print(x) #print -> None


# def say_hi():
#     return "hi"

# x = say_hi()
# print(x)

# #===================================

# big = 2 ** 100
# print(big)            # 1267650600228229401496703205376

# print(10 ** 50 + 1)   # works perfectly, no overflow

# # Factorial of 30 (exceeds 64-bit range)
# import math
# print(math.factorial(30))   # 265252859812191058636308480000000

# print(0.1 + 0.2) 

# #===============================

# pi = 3.14159265
# print(f"{pi:.3f}")            # 3.14        (2 decimal places)
# print(f"{1234567:,}")         # 1,234,567   (thousands separator)
# print(f"{0.256:.3%}")         # 25.6%       (percentage)
# print(f"{5:04d}")             # 005         (zero-padded to 3 digits)
# print(f"{'hi':>8}|")          #       hi|   (right-aligned in width 8)
# print(f"{'hi':<8}|")          # hi      |   (left-aligned)
# print(f"{'hi':^8}|")          #   hi    |   (centered)

# x = 10
# print(f"{x = }")                # x=10

names = ["Asha", "Ravi", "Meera"]
scores = [85, 90, 78]
print(dict(zip(names, scores)))   

test = 'abc'
firts = test[0:1]

new = test.strip(firts)
print(new)
print(test)