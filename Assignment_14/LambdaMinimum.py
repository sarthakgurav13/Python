Min = lambda No1,No2 : No1 if No1<No2 else No2

def main():
    iValue1 = int(input("Enter the Number : "))
    iValue2 = int(input("Enter the Number : "))
    iRet = Min(iValue1,iValue2)
    print("Minimum number is ",iRet)
    
if __name__=="__main__":
    main()