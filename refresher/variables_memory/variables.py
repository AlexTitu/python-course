# my_var = 10
# print(my_var)
# print(id(my_var))
# print(hex(id(my_var)))

# greeting = 'hello'
# print(greeting)
# print(id(greeting))
# print(hex(id(greeting)))

# other_var = my_var
# print(other_var)
# print(id(other_var))
# print(hex(id(other_var)))

import sys # not using and integer because answer is a bit difficult
import ctypes
a = [1, 2, 3] # object in memory at some memory address
print(id(a))
print(sys.getrefcount(a)) # 2 because of passing the reference in the function call

def ref_count(address: int):
    return ctypes.c_long.from_address(address).value

# we can get ref count by passing the address
print(ref_count(id(a))) # although we are passing id(a), it is getting evaluated first and then it's value is passed to ref_count
# by the time ref_count is called id() has finished running has released it's pointer to the referenced address

b = a
print(id(b))
print(ref_count(id(a)))
c = a
print(ref_count(id(a)))
c = 10 # ref count becomes 2
print(ref_count(id(a)))
b = None # ref count becomes 1 - gets set to a new actual object that will be stored at a different address
print(ref_count(id(a)))
a_id = id(a) # wanting to still at the original memory address
a = None
print(ref_count(a_id)) # the answer here can be different at times
# I get 0 as ref count but in a notebook, we may still get 1 as a result or weird values 
# depending if the computer will use or not that address in the meantime - Object from memory gets tossed and becomes available for something else