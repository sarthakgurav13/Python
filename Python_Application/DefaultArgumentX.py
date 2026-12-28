def Area(Radius,PI=3.14):           #Default Argument
    Result = None
    Result = PI * (Radius*Radius)
    return Result


def main():
    Ans =Area(10.5)
    print(Ans)

    Ans =Area(10.5,7.5) #if we specify the argument then default don't work PI = 7.5 is use not default
    print(Ans)
    

if __name__== "__main__":
    main()