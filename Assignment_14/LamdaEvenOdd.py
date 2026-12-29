Odd = lambda No1 : True if No1%2 !=0 else False

def main():
    iValue = int(input("Enter the Number : "))
    iRet = Odd(iValue)

    print(iRet)

    
if __name__=="__main__":
    main()