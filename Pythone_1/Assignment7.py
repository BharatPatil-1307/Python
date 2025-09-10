def Display(iNo1):
    
    if iNo1 < 10:
        print("Hello")
    else:
        print("Demo")
    
    

def main():
    
    iValue = int(input("Enter number : "))
    
    Display(iValue)

if __name__ == "__main__":
    main()