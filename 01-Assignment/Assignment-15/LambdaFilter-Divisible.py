Divisible = lambda List : List % 3 == 0 and List % 5 == 0

def main():
    Data = list()
    
    Size = int(input("Enter size of list : "))
    
    if (Size <= 0):
            print("Size must be positive or greater than zero")
            return
    
    for i in range(Size):
        no = int(input(""))
        Data.append(no)
        
    FData = list(filter(Divisible, Data))
    
    print("Data is divisible by both 3 and 5 after filter : ", FData)
        
if __name__ == "__main__":
    main()