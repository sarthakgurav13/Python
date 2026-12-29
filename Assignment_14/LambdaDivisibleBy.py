Division = lambda No1 : True if No1%5==0 else False

def main():
    iValue = int(input("Enter the Number : "))
    iRet = Division(iValue)

    print(iRet)

    
if __name__=="__main__":
    main()