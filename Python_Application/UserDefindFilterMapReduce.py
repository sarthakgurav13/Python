def  CheckEven(No):
    return ((No % 2) == 0)

def Increment(No):
    return No+ 1

def Addition(A,B):
    return A+B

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

#3,5,7,9
def reduceX(task,Elements):
     
    Ret = 0

    for No in Elements:
        Ret = task(Ret,No)

    return Ret
         
        


def main():
    Data = [1,2,3,4,5,6,7,8,9]

    print("Input Data ",Data)

    fData = list(filterX(CheckEven,Data))

    print("data after filter : ",fData)     #2,4,6,8

    mData = list(mapX(Increment,fData))

    print("Data after map : ",mData)        #3,5,7,9

    Rdata = reduceX(Addition,mData)

    print("Data after Reduce ", Rdata)      #


if __name__ == "__main__":
    main()
