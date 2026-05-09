# repeats a code of block as long as an expression is true
def main():
    i = 5
    # this does not guarantee that the while loop will run at all
    # especially if i = 5
    while i < 5:
        print(i)
        i+=1

    # other languages have do whiles loop that run at least once the code
    # way to emulate in python
    
    i = 5

    while True: # infinite loop
        print(i)
        
        if i >= 5: # termination statement at the end
            break # terminate

    # other times when this could be useful: entering name in console
    # making sure its longer than 2 characters, only printable characters and alphabetic letters

    min_length = 2
    # name = input("Please enter your name: ")
    # never a good idea to type code twice
    # while not(len(name) >= min_length and name.isprintable() and name.isalpha()): # Infinite loop until valid name
    #     name = input("Please enter your name: ")

    # refactored code
    # while True:
    #     name = input("Please enter your name: ")
    #     if len(name) >= min_length and name.isprintable() and name.isalpha():
    #         break

    # print("Hello, {0}".format(name))

    # break statement breaks out of the loop, it terminates it imediately
    # continue statement just skips over a iteration step of the loop and anything found below it + redo condition check
    a = 0
    while a < 10:
        a += 1
        if a % 2 == 0:
            continue
        print(a)

    # while loop also has an else clause. The clause will execute if 
    # and only if the while loop did not encounter a break statement - terminates normally
    l = [1, 2, 3]
    val = 10
    idx = 0
    # found = False
    # while idx < len(l):
    #     if l[idx] == val:
    #         found = True
    #         break
    #     idx += 1

    # if not found:
    #     l.append(val)

    # improved version without keeping track of the flag
    while idx < len(l):
        if l[idx] == val:
            break
        idx += 1
    else:
        l.append(val)

    print(l)


if __name__ == "__main__":
    main()
