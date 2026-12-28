Age = int(input("Enter your age : "))

if((Age >= 0)and(Age <= 10)):
    print("Tiket price : Free ")
elif((Age >= 11)and(Age <= 40)):
    print("Tiket price  : 1000")
elif((Age >= 41)and(Age<=65)):
    print("Tiket price  : 700")
else:
    print("Tiket price  : 500")

