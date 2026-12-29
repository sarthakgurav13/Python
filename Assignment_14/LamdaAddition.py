Add = lambda No1,No2 : No1+No2

def main():
    iValue1 = int(input("Enter the Number : "))
    iValue2 = int(input("Enter the Number : "))
    iRet = Add(iValue1,iValue2)
    print("Addition of  number is ",iRet)
    
if __name__=="__main__":
    main()