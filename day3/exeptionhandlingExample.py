try:
    a = int(input("Enter your Number : "))
    print(10/num)
except ZeroDivisionError:
    print("Dont divide By Zero...")
except ValueError:
    print("Type only Number")
