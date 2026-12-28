def Addition(No1,No2):
    Result = None
    Result = No1+No2
    return Result

def main():
    Ans = Addition(10,11)
    print(Ans)
    print(type(Ans))

    Ans = Addition(10.2,11.5)
    print(Ans)
    print(type(Ans))

    Ans = Addition("Jay","Ganesh")
    print(Ans)
    print(type(Ans))


if __name__== "__main__":
    main()