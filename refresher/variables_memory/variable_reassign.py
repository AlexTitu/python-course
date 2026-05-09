a = 10 # object of type int in memory
print(a)
print(hex(id(a))) # memo address
print(type(a))
# memory address of a will change slightly
# reassign reference of a to a different object
a = 15
print(a)
print(hex(id(a))) # memo address
print(type(a))
# the same happens
a = a + 1
print(a)
print(hex(id(a))) # memo address
print(type(a))

# looking at the memory addreses of a and b
# that store the same exact value - they will reuse that objects reference
a = 10
b = 10
print(hex(id(a))) # memo address
print(hex(id(b)))
