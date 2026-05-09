# continuation of while loop discussion 
# but with the specific topic of how break and continue behave when inside a try stmnt inside a loop

# try ..runs a piece of code.. except .. clause runs when we have to trap specific exceptions .. finally - always runs even when there's an exception

a = 10
b = 0

# try:
#     a/b
# except ZeroDivisionError:
#     print("Division by 0")
# finally:
#     print("This always executes")

a = 0
b = 10
while a < 4:
    print('-----------------')
    a += 1
    b -= 1

    try:
        a/b
        # continue here will skip over main code if it's run correctly and when not, it goes into except+finally+main
    except ZeroDivisionError:
        print('{0}, {1} - division by 0'.format(a, b))
        break
    finally: # this will always run, even if there is a continue or break in the try/except
        print("{0}, {1} - always executes".format(a, b))
    
    print("{0}, {1} - main loop".format(a, b))
else:
    # if break is never encountered - no zero division error
    print("Code executed without Zero Div Err")