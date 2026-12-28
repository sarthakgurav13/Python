def Summation(Values):
    Sum = 0
    
    for X in Values:
        Sum = Sum + X

    print("Summation is ",Sum)

def main():
    Data = []

    Size =  int(input("Enter Number the number  "))

    print("Enter Number of elements ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    Summation(Data)

    

if __name__== "__main__":
    main()