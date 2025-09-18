while True:
    first_performance = input("Please enter do you want positive or negative performance (positive/negative): ")
    print("_" * 90)

    if first_performance == "positive":
        start = int(input("please enter first number: "))
        stop = int(input("please enter second number: "))
        step = int(input("please enter step: "))

        if start >= stop:
            print("invalid number!!!")
            break

        while start <= stop:
            print("Current is:", start)
            start += step

    elif first_performance == "negative":
        start = int(input("Enter first number: "))
        stop = int(input("Enter second number: "))
        step = int(input("Enter step: "))

        if start <= stop:
            print("invalid number!!!")
            break

        while start >= stop:
            print("Current is:", start)
            start += step

    print("_" * 90)
    choice = input("Do you want to continue this performance?(yes/no): ")
    if choice == "no":
        break
print("Thank you for using the program!!!")