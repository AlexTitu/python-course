# Classes in Python - much more detailed in OOP section
# creating one
# class Rectangle:
#     # we need an initializor
#     # there are two steps when we create our rectangle class:
#     # 1. The 'new' step that is also in Java and C++
#     # 2. The initializor is a new step that happens after that, after object has been created
    
#     # it is an instance method that has as first argument of the method the object itself - instance just created
#     def __init__(self, width, height): # dunder init method that runs once the object has been created - instanced
#         # set properties/attributes of the class - value attributes = properties as opposed to methods whom are callable
#         # there's no data encapsulation going on - it does not matter in Python
#         self.width = width # the object that was just created.width
#         self.height = height


# r1 = Rectangle(10, 20)
# print(r1.width)
# r1.width = 100
# print(r1.width)

# adding attributes that are actually callable - methods
# class Rectangle:
#     # we need an initializor
#     # there are two steps when we create our rectangle class:
#     # 1. The 'new' step that is also in Java and C++
#     # 2. The initializor is a new step that happens after that, after object has been created
    
#     # it is an instance method that has as first argument of the method the object itself - instance just created
#     def __init__(self, width, height): # dunder init method that runs once the object has been created - instanced
#         # set properties/attributes of the class - value attributes = properties as opposed to methods whom are callable
#         # there's no data encapsulation going on - it does not matter in Python
#         self.width = width # the object that was just created.width
#         self.height = height

#     # instance method - receive object we are working on
#     def area(self):
#         return self.width * self.height
#     # if self is not used, it is not imediatly visible that the method is an instance instead of class or static
#     def perimeter(self):
#         return 2*(self.height + self.width)
    
# r1 = Rectangle(10, 20)

# print("Area = {0}".format(r1.area()))
# print("Perimeter = {0}".format(r1.perimeter()))

# print(str(r1)) # object @ memory adress
# print(hex(id(r1)))

# adding a method for the print of the object
# adding attributes that are actually callable - methods
class Rectangle:
    # we need an initializor
    # there are two steps when we create our rectangle class:
    # 1. The 'new' step that is also in Java and C++
    # 2. The initializor is a new step that happens after that, after object has been created
    
    # it is an instance method that has as first argument of the method the object itself - instance just created
    def __init__(self, width, height): # dunder init method that runs once the object has been created - instanced
        # set properties/attributes of the class - value attributes = properties as opposed to methods whom are callable
        # there's no data encapsulation going on - it does not matter in Python
        self.width = width # the object that was just created.width
        self.height = height

    # instance method - receive object we are working on
    def area(self):
        return self.width * self.height
    # if self is not used, it is not imediatly visible that the method is an instance instead of class or static
    def perimeter(self):
        return 2*(self.height + self.width)
    
    def to_string(self):
        return "Rectangle: width={0}, height={1}".format(self.width, self.height)
    
    # We can also overload what str(r1) actually does
    # Overwrite and define our special method for str - we have magic/dunder methods# 
    
    def __str__(self):
        return "Rectangle: width={0}, height={1}".format(self.width, self.height)
    
    # print(r1) # When using jupiter notebook or the python interpreter in a console - you still get the object + adress as print
    # For lists [1, 2, 3] this would work to convert to str - it does not say its a list at some adress if you just print the list
    # there is a different special method that needs to be implemented
    def __repr__(self): # representation
        return 'Rectangle({0}, {1})'.format(self.width, self.height) # it's a string that shows how you would build the object up again - if possible - sometimes it cant be done to # variables

    def __eq__(self, other):
        # Comparing two objects
        # Have to first check other is an Rectangle - type is too restrictive - can find the type of other but it does not handle if Rectangle is subclassed!
        if isinstance(other, Rectangle): # is instance will do correctly even in subclasses
            return self.width == other.width and self.height == other.height # more expressive
        else:
            return False
        
    # There are also special methods for less than (__lt__) or greater than (__gt__), less or equal to(__le__), (__ne__ - not equal)...
    def __lt__(self, other):
        if isinstance(other, Rectangle):
            return self.area() < other.area()
        else:
            return NotImplemented # We don't raise an exception - we return an not implemented value
    
r1 = Rectangle(1, 20)

print(r1.to_string())
print(str(r1))
print(repr(r1))

r2 = Rectangle(10, 20)

print(r1 is not r2) # clear different adresses - different objects
print(r1 == r2) # if the special method is not defined, then this results in address/object comparison - __eq__ - how to compare objects

print(r1 == 100) # eq gets called even though the other object isn't a rectangle with props
print(r1 < r2)
print(r2 > r1) # it called the __gt__ for r2 which is not impl -> What it does it flips the comparison and does r1 < r2
# print(r1 <= r2) # it says not supported since it is not implemented


# Taking a look at the properties that we have - width, height - Java perspective
class Rectangle:
   
    def __init__(self, width, height): 
        # making width and height private variables - there is no such thing as private, but can be denoted with _ as convention
        self._height = height
        self._width = width

    def get_width(self):
        return self._width
    
    def set_width(self, width):
        if width <= 0:
            raise ValueError("Width must be positive")
        else:
            self._width = width

    def get_height(self):
        return self._height
    
    def set_height(self, height):
        if height <= 0:
            raise ValueError("Height must be positive")
        else:
            self._height = height

    def __str__(self):
        return "Rectangle: width={0}, height={1}".format(self._width, self._height)

    def __repr__(self): # representation
        return 'Rectangle({0}, {1})'.format(self._width, self._height) # it's a string that shows how you would build the object up again - if possible - sometimes it cant be done to # variables

    def __eq__(self, other):
        if isinstance(other, Rectangle): # is instance will do correctly even in subclasses
            return self._width == other._width and self._height == other._height # Should use the getter instead of private prop
        else:
            return False

r1 = Rectangle(10,20)
# print(r1.width) # After changing name of property in won't work anymore. Setting directly will still work = Monkey Patching - creating new attribute for the object
# r1.width = -100 # allowing direct access to properties - constrain the range of values so negatives appear
# print(r1)   # in languages like java and Python, the constraint is done through encapsulation - GET and SET methods
print(r1._width)
r1.width = -100 # Setting directly will still work = Monkey Patching - creating new attribute for the object at runtime
print(r1)
r1.set_width(100)
print(r1.get_width())
print(r1)
# Java: Have to start with encapsulation from the get go so you can have control over how you can get and set properties right inside the class
# Python: It doesn't actually matter!

# Taking a look at the properties that we have - width, height - Pythonic perspective
class Rectangle:
   
    def __init__(self, width, height): 
        # making width and height private variables - there is no such thing as private, but can be denoted with _ as convention
        self.height = height # using setters inside init so logic is kept
        self.width = width

    # instance method to return the width - use @property decorator - getter for width
    @property
    def width(self):
        return self._width
    
    @width.setter # further explained on how it works later in course
    def width(self, width): # we don't have overloaded methods in python - it works because @property modifies where the func is
        if width <= 0:
            raise ValueError("Width must be positive")
        else:
            self._width = width
    
    @property
    def height(self):
        return self._height

    @height.setter # further explained on how it works later in course
    def height(self, height): # we don't have overloaded methods in python - it works because @property modifies where the func is
        if height <= 0:
            raise ValueError("Width must be positive")
        else:
            self._height= height

    def __str__(self):
        return "Rectangle: width={0}, height={1}".format(self._width, self._height)

    def __repr__(self): # representation
        return 'Rectangle({0}, {1})'.format(self._width, self._height) # it's a string that shows how you would build the object up again - if possible - sometimes it cant be done to # variables

    def __eq__(self, other):
        if isinstance(other, Rectangle): # is instance will do correctly even in subclasses
            return self.width == other.width and self.height == other.height # Should use the getter instead of private prop
        else:
            return False

# let's suppose this is the released version - no getters, setters or private properties
# but then let's suppose we want to stop people from setting the width to -100
# Solution: Writing Getter/Setter but without breaking our backward compat
# Python allows doing that. Thus you create getters and setters only when 100% needed
# Not having to use a getter would be more efficient
r1 = Rectangle(10,20)
print(r1.width) # using the property decorator allows python to access the width via getter
r1.width = 100 # Setting directly will not work since we don't have a setter
print(r1)

r1 = Rectangle(-100,20)
print(r1)