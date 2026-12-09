fruits = ["apple", "cherry", "banana"]
vegetables = ["spinach"]
numbers = [1, 2, 3]

print(len(numbers))
print(sorted(fruits))
print(fruits.append("orange"))
print(numbers.insert(1, 1.5))
print(numbers.remove(1.5))
print(fruits.pop())
print(vegetables.clear())

print('========With Copy============')

vegetables = ["spinach"]
new_vegetables = vegetables
new_vegetables.append("carrot") # ['spinach', 'carrot']
print(new_vegetables) # ['spinach', 'carrot']

print(vegetables)

print('========Without Copy============')

vegetables = ["spinach"]
new_vegetables = vegetables.copy()
new_vegetables.append("carrot")
print(vegetables) # ['spinach']
print(new_vegetables) # ['spinach', 'carrot']

print('========Extend vs Append============')

# what is the difference between .extend() and .append() for extending list
list_A = [1, 2, 3]
list_B = [4, 5, 6]

list_B.append(list_A) # Output: [4, 5, 6, [1, 2, 3]]

print(list_B)

list_A = [1, 2, 3]
list_B = [4, 5, 6]

list_B.extend(list_A) # Output: [4, 5, 6, 1, 2, 3]

print(list_B)

print('========Without Comprehension============')

fruits = ["apple", "banana", "cherry", "date", "elderberry"]
fruit_with_a = []

for fruit in fruits:
    if "a" in fruit:
        fruit_with_a.append(fruit.upper())

print(fruit_with_a) # Output: ['APPLE', 'BANANA', 'DATE']

print('========With Comprehension============')

fruits = ["apple", "banana", "cherry", "date", "elderberry"]
fruit_with_a = [fruit.upper() for fruit in fruits if 'a' in fruit]

print(fruit_with_a) # Output: ['APPLE', 'BANANA', 'DATE']

print('========Slicing============')

students = ["andi", "budi", "cinta", "doni"]
coordinate = (-6.2, 106.8)

some_students = students [2:]
print(some_students) # ["cinta", "doni"]

some_students = students [ :2]
print(some_students) # ["andi", "budi"]

some_students = students [0:3:2]
print(some_students) # ["andi", "cinta"]

location = coordinate[ : ]
print(location) # (-6.2, 106.8)

print('========Sets============')
favorite_movies = {"Inception", "Interstellar", "Spiderman: No Way Home", "Insidious"}

favorite_movies.add("The Hulk")
# {'Interstellar', 'The Hulk', 'Spiderman: No Way Home', 'Insidious', 'Inception'}
print(favorite_movies)
favorite_movies.update(["The Matrix", "Searching"])
# {'Interstellar', 'The Matrix', 'Inception', 'The Hulk', 'Searching', 'Insidious', 'Spiderman: No Way Home'}
print(favorite_movies)
favorite_movies. remove("Spiderman: No Way Home")
# {'Insidious', 'Inception', 'Searching', 'The Hulk', 'Interstellar', 'The Matrix'}
print(favorite_movies)
favorite_movies.discard("La La Land")
# No error is raised, even though "La La Land" is not in the set
# {'Searching', 'Inception', 'Insidious', 'The Hulk', 'The Matrix', 'Interstellar'}
print(favorite_movies)
discarded = favorite_movies.pop()
# discarded = "Inception" (randomly selected)
# favorite_movies = {'Insidious', 'The Hulk', 'Interstellar', 'The Matrix', 'Searching'}
print(favorite_movies)
favorite_movies.clear()
# {}
print(favorite_movies)