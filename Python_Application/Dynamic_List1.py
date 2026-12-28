def main():
    Data = []

    Size =  int(input("Enter Number the number  "))

    print("Enter Number of elements ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Uesr Entered data ",Data)

if __name__== "__main__":
    main()