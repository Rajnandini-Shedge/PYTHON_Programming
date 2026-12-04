#Accept N numbers from user and return the largest number. 

def Maximum(elements):

    largest = elements[0]
    for i in elements[1:]:
        if i > largest:
            largest = i
    
    return largest
        
def main():
    Value = int(input("Enter the number of elemnents : "))
    List = []
    for i in range(Value):
        List.append(int(input()))

    Ret = Maximum(List)

    print("Maximum number is : ",Ret)
if __name__ == "__main__":
    main()
