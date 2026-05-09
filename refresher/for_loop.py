# C style for loop
# for (int i; i < 5; i++) {...} <loop variable run once at start, condition to continue executing, piece of code run at the end of each iteration>
# Something that just does repetition

# Not the same case in Python

# Definition of an iterable in Python: An object capable of returning values one at a time. - not a collection of values
# It will be clarified when looking at iterators, generators. Not only a list of stuff. List are iterables but not only.

# For loop will be something that will allow us to iterate over an iterable. Get the next value as it is running the loop
# Rewrite in Python - closest is while, as it can be done also in C
i = 0

while i < 5:
    print(i)

    i += 1

i = None # When we will look at memory allocation, this will be done auto - not helpful

# A simple iterable that we can create - range function which is an iterable object
# Closer to a foreach of Java
for i in range(5): # it is definitely not the same as first - it asks for the next value of iterable object
    print(i)

for i in [1, 2, 3, 4]:
    print(i)

for c in 'hello':
    print(c)

for x in ('a', 'b', 'c', 4):
    print (x)

for x in [(1,2), (3,4), (5,6)]:
    print(x)

# unpacking tuples
for i, j in [(1,2), (3,4), (5,6)]:
    print(i, j)

# break and continue just as with the while loop
for i in range(5):
    if i == 3:
        continue
    print (i)

for i in range(5):
    if i == 3:
        break
    print (i)

# else clause
for i in range(1, 8):
    print(i)
    if i % 7 == 0:
        print("Multiple of Seven found")
        break

else:
    print("No multiples of Seven found in the range")

# try catch inside the for loop it works exactly as with the while clause

for i in range(5):
    print('-------------')
    try:
        10/(i-3)
    except ZeroDivisionError:
        print('Divided by zero')
        continue
    finally: # closing connection, transactions, files
        print("Always run")
    print(i)

# Standard techniques of iterating over an iterable
s = 'hello'
# what you don't get here is the index of the iterable (One that is indexable) - string list tuples 
# iterables that have an index
# sets and dictionaries are iterable but they are not indexed
# key, values and key:values are iterable but works differently

for c in s:
    print(c)

# how to get index back
# tempted to do this...
i = 0
for c in s:
    print(i, c)
    i += 1

# using indexing - simpler
for i in range(len(s)): # last item of range not included
    print(i, s[i])

# even better way
for i, c in enumerate(s): # it will return the index and the element (value)
    print(i, c)