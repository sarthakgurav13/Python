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