import Marvellous_List

def main():
    Data = []

    Size =  int(input("Enter Number the number  "))

    print("Enter Number of elements ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    Answer =  Marvellous_List.Summation(Data)

    print("Summation is :",Answer)

    

if __name__== "__main__":
    main()