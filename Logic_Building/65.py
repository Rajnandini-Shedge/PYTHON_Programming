# Accept N numbers from user and accept one another number as NO , return frequency of NO form it. 

def Frequency(elements,No):

    Count = 0

    for element in elements:
        if element == No:
            Count = Count + 1
                        
    return Count

def main():
    Value = int(input("Enter the number : "))
    No=(int(input("Searh frequency of :")))
    List = []
    for i in range(Value):
        List.append(int(input()))

    Ret = Frequency(List,No)

    print("Frequency of 11 : ",Ret)
    
if __name__ == "__main__":
    main()
