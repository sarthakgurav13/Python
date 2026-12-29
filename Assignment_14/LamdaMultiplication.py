Mul = lambda No1,No2 : No1*No2

def main():
    iValue1 = int(input("Enter the Number : "))
    iValue2 = int(input("Enter the Number : "))
    iRet = Mul(iValue1,iValue2)
    print("Multiplication of  number is ",iRet)
    
if __name__=="__main__":
    main()