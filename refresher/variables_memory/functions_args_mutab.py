#immutable - safe to a certain degree
def process(s):
    print('Initial s # = {0}'.format(hex(id(s))))
    s = s + 'world'
    print('Final s # = {0}'.format(hex(id(s))))
   
my_var = 'hello' # should have 2 different addreses
print('my_var # = {0}'.format(hex(id(my_var))))
process(my_var) # pass by ref
print('my_var # = {0}'.format(hex(id(my_var)))) # still the same

# mutable object - no safety
def modify_list(lst):
    print('Initial s # = {0}'.format(hex(id(lst))))
    lst.append(100)
    print('Final s # = {0}'.format(hex(id(lst))))

my_list = [1, 2, 3]
print('my_list # = {0}'.format(hex(id(my_list))))
modify_list(my_list) # pass by ref - shared reference
print('my_list = {0}'.format(my_list)) # same obj changed value

# tuple exception
# cannot modify tuples, but the objects of the collection
def modify_tuple(t):
    print('Initial t # = {0}'.format(hex(id(t))))
    t[0].append(100) # is list
    print('Final t # = {0}'.format(hex(id(t))))

my_tuple = ([1,2], 'a')
print(my_tuple)
print('my_tuple # = {0}'.format(hex(id(my_tuple))))
modify_tuple(my_tuple) # pass by ref - shared reference
print('my_tuple = {0}'.format(my_tuple)) # same obj changed value of first element