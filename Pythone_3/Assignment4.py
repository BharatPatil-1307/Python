
def DisplayConvert(Cvalue):
    if 'A' <= Cvalue => 'Z':
        print("Upadeted : ",Cvalue.lower())
    else:
        print("Upadeted : ",Cvalue.upper())


def main():
    
    print("Enter the Charecter:")
    cValue = input().strip()
    DisplayConvert(cValue)

if __name__== "__main__":
    main()