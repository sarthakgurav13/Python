def  CheckEven(No):
    return ((No % 2) == 0)

def Increment(No):
    return No+ 1


def filterX(task,Elements):
    Result = []

    for No in Elements:
        Ret = task(No)

        if(Ret==True):
            Result.append(No)

    return Result

def mapX(task , Elements):

    Result = []

    for No in Elements:
        Ret = task(No)
        
        Result.append(Ret)

    return Result

def main():
    Data = [1,2,3,4,5,6]

    print("Input Data ",Data)

    fData = list(filterX(CheckEven,Data))

    print("data after filter : ",fData)

    mData = list(mapX(Increment,fData))

    print("Data after map : ",mData)


if __name__ == "__main__":
    main()
