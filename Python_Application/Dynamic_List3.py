def main():
    Data = []

    Size =  int(input("Enter Number the number  "))

    print("Enter Number of elements ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    Sum = 0

    for X in Data:
        Sum = Sum + X

    print("Summation is ",Sum)

if __name__== "__main__":
    main()