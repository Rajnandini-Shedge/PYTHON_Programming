#Accept N numbers from user and return the smallest number. 

def Minimum(elements):

    smallest = elements[0]
    for i in elements[1:]:
        if i < smallest:
            smallest = i
    
    return smallest
        
def main():
    Value = int(input("Enter the number of elemnents : "))
    List = []
    for i in range(Value):
        List.append(int(input()))

    Ret = Minimum(List)

    print("Smallest number is : ",Ret)
if __name__ == "__main__":
    main()
