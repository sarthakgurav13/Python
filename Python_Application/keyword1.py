def Display(Name,Marks,Age):
    print("Students name :",Name)
    print("Students Marks :",Marks)
    print("Students Age :",Age)

def main():
    Display(Marks=34,Name="Rahul",Age=78.90)         #Keyword arg/para
    #Display(Name="Pojaa",Age=36,90.89)             not allowed
    


if __name__== "__main__":
    main()