
def Display(iNo):
    iCnt = 0
    if iNo > 10:
        print("Demo")
    else:
        print("Hello")

def main():
    iValue = 0
    print("Enter number :" )
    iValue = int(input())
    Display(iValue)


if __name__== "__main__":
    main()