try:
    user_input = input("Enter a number: ")
    number = float(user_input)
    result = 100 / number
    print(f"Result: {result}")
except ZeroDivisionError:
    print("Zero se divide nahi kar sakte!")
except ValueError:
    print("Sirf number enter karo!")

