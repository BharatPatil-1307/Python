
def printfEven(iNo):
    if iNo <= 0:
        return
    
    for iCnt in range(1, iNo*2+1):
        if iCnt % 2 == 0:
            print(iCnt)

def main():
    iValue = 0

    print("Enter Number :")
    iValue = int(input())
    printfEven(iValue)

if __name__ == "__main__":
    main()