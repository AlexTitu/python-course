def main():
    a = 6

    if a < 5:
        print('A less than 5')
    else:
        print('A greater equal than 5')

    a = 10

    # nested
    if a < 5:
        print('a < 5')

    else:
        if a < 10:
            print('5<= a < 10')
        else:
            print('a >= 10')

    # there is no switch case only elif
    if a < 5:
        print('a < 5')
    elif a < 10:
        print("5 <= a <10")
    elif a < 15:
        print("10 <= a <15")
    else:
        print("a > 15")

    # Conditional expression - ternary operator
    # x if (condition true) else y
    a = 25
    if a < 5:
       b = 'a < 5'
    else:
       b = "a >= 5"
    print(b)
    b = 'a < 5' if a < 5 else "a >= 5"
    print(b)
if __name__ == "__main__":
    main()
