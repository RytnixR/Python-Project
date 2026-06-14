a = int(input("Enter no.: "))

match a:
    case 1:
        print("case is 1")
    case 2:
        print("case is 2")
    case 3:
        print("case is 3")
    case 4:
        print("case is 4")
    case _:
        print("no match found")