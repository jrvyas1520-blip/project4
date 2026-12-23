data = []

while True:
    print("welcome to the data analyzer and transformer program")
    print('main menu:')
    print("1. input data")
    print("2. display data summry")
    print("3. calculate factorial")
    print("4. filter data by threshold")
    print("5. sort data")
    print("6. display dataset statistics")
    print("7. exit program")

    choice = input("please enter your choice: ")

    if choice == "1":
        raw = input("enter data for 1D array(separated by spaces): ")
        data = list(map(int, raw.split()))
        print('data has been stored successfully')

    elif choice == "2":
        if len(data) == 0:
            print('please enter the data first (operation 1):')
        else:
            print("data summary:")
            print("total elements:", len(data))
            print("minimum value:", min(data))
            print("maximum value:", max(data))
            print("sum of all values:", sum(data))
            print("average value:", sum(data) / len(data))
    elif choice == '3':
        number=int(input('Enter number to get fectorial:'))
        def factorial(n):
            if n <=1:
                return 1
            return n * factorial(n-1)
        print(factorial(number))

    elif choice == "4":
        if len(data) == 0:
            print('please enter the data first (operation 1):')
        else:
            t = int(input("enter the threshold: "))
            big = list(filter(lambda x: x >= t, data))
            double = list(map(lambda x: x * 2, big))
            print("filtered:", big)
            print("double:", double)

    elif choice == "5":
        if len(data) == 0:
            print('please enter the data first (operation 1):')
        else:
            copy = data.copy()
            copy.sort()
            print("sorted 1D (sort):", copy)

    elif choice == "6":
        if len(data) == 0:
            print('please enter the data first (operation 1):')
        else:
            print("Dataset Statistics:")
            print("Count:", len(data))
            print("Sum:", sum(data))
            print("Average:", sum(data) / len(data))

    elif choice == "7":
        print("Exiting program. Goodbye!")
        break
