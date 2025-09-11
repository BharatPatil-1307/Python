
def DisplayVowel(Cvalue):
    if Cvalue == 'A' or Cvalue == 'E' or Cvalue == 'I' or Cvalue == 'O' or Cvalue == 'U' or Cvalue == 'a' or Cvalue == 'e' or Cvalue == 'i' or Cvalue == 'o':
        return True
    else:
        return False


def main():
    
    print("Enter the Charecter:")
    cValue = input().strip()
    bRet = DisplayVowel(cValue)

    if bRet == True:
        print("It is Vowel...")
    else:
        print("It is not Vowel...")

if __name__== "__main__":
    main()