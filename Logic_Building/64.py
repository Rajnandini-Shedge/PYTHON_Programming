# Accept N numbers from user and return frequency of 11 form it. 

def CountFreq(elements):

    Count = 0

    for element in elements:
        if element == 11:
            Count = Count + 1
                        
    return Count

def main():
    Value = int(input("Enter the number : "))
    List = []
    for i in range(Value):
        List.append(int(input()))

    Ret = int(CountFreq(List))

    print("Frequency of 11 : ",Ret)

if __name__ == "__main__":
    main()
