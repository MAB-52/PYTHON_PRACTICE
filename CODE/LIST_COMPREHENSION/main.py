numbers = [1,2,3,4,5,6,7,8,9,10]
square_list = [n ** 2 for n in numbers]
print(square_list)

#=====================
words = ["java", "python", "sql", "docker"]
dict_word = {word: len(word) for word in words}
print(dict_word)

#======================
names = ["Rahul", "Priya", "Amit", "Pooja", "Anil", "Ravi","MB"]
lowernames = [name.lower() for name in names]
print(lowernames)
firstletter = {lowername[0].upper() for lowername in lowernames}
print(firstletter)