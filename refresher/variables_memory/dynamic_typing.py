a = 'hello' # a is referencing an object in memory of the string
print(type(a)) # TYPE of the referenced object
a = 10 # changing a's reference
print(type(a))
a = lambda x: x**2
print(type(a))
a = 3 + 4j
print(type(a))