# Accept N numbers from user check whether that numbers contains 11 in it or not. 

def Check(elements):

    for element in elements:
        if element == 11:
            return True
                        
    return False

def main():
    Value = int(input("Enter the number : "))
    List = []
    for i in range(Value):
        List.append(int(input()))

    Ret = int(Check(List))

    if Ret == True:
        print("Eleven is present")
    else:
        print("Eleven is absent")

if __name__ == "__main__":
    main()
