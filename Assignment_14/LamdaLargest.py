Lar = lambda No1,No2,No3 : No1 if (No1>No2 and No1>No3) else No2 if (No2>No1 and No2>No3) else No3

def main():
    iValue1 = int(input("Enter the Number : "))
    iValue2 = int(input("Enter the Number : "))
    iValue3 = int(input("Enter the Number : "))
    iRet = Lar(iValue1,iValue2,iValue3)
    print("Largest number is ",iRet)
    
if __name__=="__main__":
    main()