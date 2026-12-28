import os
import multiprocessing

def SumEven():
    print("Sum Even Process Started with PID",os.getpid())
    print("PID of Parent of SumEven is :",os.getppid())
   

def SumOdd():
   
    print("Sum Odd Process Started with PID : ",os.getpid())
    print("PID of Parent of SumOdd is :",os.getppid())
    

def main():

    print("Main Processs started with PID : ",os.getpid())
    print("PID of Parent procees of main preocess : ",os.getppid())

    t1 = multiprocessing.Process(target=SumEven)
    t2 = multiprocessing.Process(target=SumOdd)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Main process Terminated ")



if __name__ == "__main__":
    main()