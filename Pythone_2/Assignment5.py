
def Display(iNo):

    if iNo % 2 == 0:
        return True
    else:
        return False

def main():
    iValue = 0

    print("Enter number :" )
    iValue = int(input())

    bRet = Display(iValue)

    if bRet == True:
        print("Number Is Even")
    else:
        print("Number Is Odd")

if __name__== "__main__":
    main()