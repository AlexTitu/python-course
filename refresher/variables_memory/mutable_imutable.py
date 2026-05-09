my_list = [1,2,3] # object
print(type(my_list))
print(my_list)
# memory address of my_list
print(hex(id(my_list)))
# can append an element
my_list.append(4)
print(my_list)
print(hex(id(my_list))) # will not change

# even if the two lists contain the same values, they are not at the same address
# two totally different objects
my_list = [1,2,3] 
my_list_1 = [1,2,3]
print(my_list_1)
print(hex(id(my_list)))

# here we did not append, we concatenated 2 objs
my_list_1 = my_list_1 + [4] #first evals right hand side
print(my_list_1) # returns a new obj
print(hex(id(my_list_1))) # new memory address

# dictionary
my_dict = dict(key1=1, key2='a') # {} - literal
print(my_dict)
print(hex(id(my_dict)))

my_dict['key3'] = 10.5
print(my_dict)
print(hex(id(my_dict))) # id will not change

# example with tuples
t = (1, 2, 3) # every element in mem are int immutable objs
print(type(t))
print(hex(id(t))) # an object in memory
print(t[0]) # first element of the tuple
print(hex(id(t[0]))) # id of the first element of tuple
print(hex(id(t[1]))) # id of the second element of tuple

# tuple that contains lists
t = ([1, 2], [3, 4])
print(hex(id(t))) # cannot add elements to tuple
# but we can access elements of the tuple

print(t[0], t[1])
# take first and second element of tuple and append a val
t[0].append(3)
t[1].append(5)
# can modify the element itself but not the tuple
print(t)
print(hex(id(t)))

# Shared REFS and Python Memory Manager
# for all immutable objects - but now always
a = 'hello'
b = a # our specificity
c = 'hello' # PMM's part
# all have same memory address
print(hex(id(a)))
print(hex(id(b)))
print(hex(id(c)))

b = 'hello world'
print(hex(id(b))) # has changed
print(hex(id(a))) # stays the same

# mutable objects
a = [1, 2, 3]
b = a # shared ref - same happens for functions
c = [1, 2, 3] # PMM will not touch and share ref
print(a)
print(hex(id(a)))
print(hex(id(b)))
print(hex(id(c)))

b.append(100) # shared ref will also change a
print(a)
print(hex(id(a)))
print(hex(id(b)))

# Shared REFS and Python Memory Manager
# for all immutable objects - but now always
a = 10
b = 10
print(hex(id(a)))
print(hex(id(b)))
a = 500
b = 500
print(hex(id(a)))
print(hex(id(b)))