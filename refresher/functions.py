def main():
    # built-in functions in python already available
    s = [1, 2, 3]
    print(len(s)) 

    # built-in func to import from some modules
    from math import sqrt

    print(sqrt(4))

    # import of module
    import math
    print(math.pi) # constant
    print(math.exp(1)) # function

    print(func_1) # you only get the function as an object itself
    print(func_1()) # to call func

    # the fact that the func takes any args - polymorphism
    print(func_2(2, 3))
    print(func_2('a', 3)) # annotation doesn't stop call

    print(func_3())

    # defining lambda functions
    # create a function without using a name for it
    # expression to return function
    print(type(func_1))

    my_func = func_3
    print(my_func())
    # lambda does the same thing but w/o naming
    # only oneliners - inline anonymous funcs - not big codeblocks
    print(lambda x: x**2)
    fn1 = lambda x: x**2 # can pass function to functions
    print(fn1(2))

# User defined functions
# are Objects that contain some stuff including our code and can be assigned to a name/variable
def func_1():
    print('running func_1')

def func_2(a: int, b: int): # documentation thing
    return a * b # there are no typing in python, only annotation

# order of the def of the functions does not matter as long as not called
def func_3():
    return func_4()

def func_4():
    return "running_func_4"


if __name__ == "__main__":
    main()
