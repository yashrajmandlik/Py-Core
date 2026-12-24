def MulTable (No):

    Result = 0

    for i in range (1,11,1):
        Result = i * No
        print(No," * ",i," = ",Result)

def main():

    Value = int (input ("Enter number of which u wannt table : "))

    MulTable(Value)

if __name__ == "__main__":
    main()