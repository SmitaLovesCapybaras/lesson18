try:
    number=int(input("Enter your age:"))
    print("the age entered is",number)
except ValueError as sm:
    print("Exception:",sm)