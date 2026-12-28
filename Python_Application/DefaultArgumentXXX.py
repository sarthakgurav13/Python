def Area(Radius=10.5,PI=3.14):  #if we pass all default value in argument thats work!
    Result = None
    Result = PI * (Radius*Radius)
    return Result


def main():
    Ans =Area()
    print(Ans)

    Ans =Area(20.5,7.5)
    print(Ans)

    
    

if __name__== "__main__":
    main()