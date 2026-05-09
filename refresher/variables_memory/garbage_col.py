import ctypes
import gc

def ref_count(address):
    return ctypes.c_long.from_address(address).value

# method that diggs into gc and tells if that object is in gc or not
def obj_by_id(object_id):
    # looking at every object in the gc
    for obj in gc.get_objects():
        if id(obj) == object_id:
            return "Object exists"
        
    return "Object not found"

# classes created with circular reference
class A:
    def __init__(self): #  constructor
        self.b = B(self) # call another class and set b variable to an instance of class b passing self (meaning instance of A)
        # B constructor will store that reference
        # Printing memory address of A and B instance
        print("A: self: {0}, b:{1}".format(hex(id(self)), hex(id(self.b))))

class B:
    def __init__(self, a): # self here and in A don't mean the same thing
        self.a = a
        print("B: self: {0}, a:{1}".format(hex(id(self)), hex(id(self.a))))

# so we can see as references go away the circular reference still remaining and not getting cleaned up
# gc.disable() - only in notebook because gc runs every time to time

my_var = A()
print(hex(id(my_var))) # the id of my var points to A - id of A - not cleaning due to circular ref
print(hex(id(my_var.b))) # the id of B instance created in A
print(hex(id(my_var.b.a))) # memory address of A found in B

# hold references of id of A and B
a_id = id(my_var)
b_id = id(my_var.b)

print(ref_count(a_id)) # 2
print(ref_count(b_id)) # 1

# looking into gc to see if object is there
print(obj_by_id(a_id))
print(obj_by_id(b_id))

# Destroying reference to A
my_var = None

print(ref_count(a_id)) # 1
print(ref_count(b_id)) # 1

# looking into gc to see if object is there
print(obj_by_id(a_id))
print(obj_by_id(b_id))

# running gc manually
gc.collect()

# looking into gc to see if object is there
print(obj_by_id(a_id)) # no longer in memory
print(obj_by_id(b_id))

print(ref_count(a_id)) # 0 - they can fluctuate if you check on that memo address later
print(ref_count(b_id)) # 0