
def Divide(iNo1):
    for i in range(1, iNo1+1):
        print(" * ")
    

def main():
    
    iValue = int(input("Enter number to print * : "))
    
    Divide(iValue)

if __name__ == "__main__":
    main()