def main():
    # implicit
    a = [1, 2, 3]
    a = [4, # item 1
         5, 6,
         7]
    a = [1 # item 1
         ,2]
    
    a = (1 # comment
         ,2 # comment
         ,3)
    
    a = {'key1': 1 #value for key 1
        , 'key2': 2 # value for key 2
        }
    
    # explicit line continuation
    a = 10
    b = 20
    c = 30

    if a > 5 \
    and b > 10 \
    and c > 20: # indent does not matter for this code
        print('Yes')

    # multiline strings
    a = '''This is a string'''
    print(a)

    a = '''This is
    a string'''
    print(a)
    # lining things nicely in the code, 
    # might look crap in the console
    a = '''This
       is a string
            that is multiline'''
    print(a)

    print(another_func())
    
def my_func(a, # this is used to store ...
            b, # comment
            c):
    print(a, b, c)

def another_func():
    # breaking indent here wont affect since is only one string, one entity
    a = """A multinline string
that is not indented in the second line"""
    return a

if __name__ == "__main__":
    my_func(10, 20, 30)
    my_func(40, # why this value
            50,
            60 # also why this
            )
    main()
