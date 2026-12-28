import time
import multiprocessing

def SumEven(No):
    Sum=0
    print("Sum Even Thread Started")
    for i in range(2,No,2):
        Sum = Sum+i

    print("Sum of Even Elements ",Sum)

def SumOdd(No):
    Sum=0
    print("Sum Odd Thread Started")
    for i in range(1,No,2):
        Sum = Sum+i

    print("Sum of Odd Elements ",Sum)

def main():

    print("Main thread started ")

    start_time = time.perf_counter()

    t1 = multiprocessing.Process(target=SumEven,args=(90000000,))
    t2 = multiprocessing.Process(target=SumOdd,args=(90000000,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    End_time = time.perf_counter()
    print(f"Time Requred : {End_time-start_time:.4f}")

    print("Main thread Terminated ")



if __name__ == "__main__":
    main()