
def Disibile(iNo):

    if iNo % 5 == 0:
        return True
    else:
        return False

def main():

    iRet = 0

    iValue = int(input("Enter number : "))

    iRet = Disibile(iValue)

    if iRet == True:
        print(iValue,"is Divisible by 5 ")
    else:
        print(iValue,"is not Divisible by 5")


if __name__ == "__main__":
    main()