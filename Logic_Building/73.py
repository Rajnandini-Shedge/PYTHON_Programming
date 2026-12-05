# Accept N numbers from user and return the difference between largest and smallest number.
def Difference(elements):

    smallest = elements[0]
    largest = elements[0]

    for i in elements[1:]:
        if i < smallest:
            smallest = i
        elif i > largest:
            largest = i 

    return largest-smallest
    
def main():
    Value = int(input("Enter the number of elemnents : "))
    List = []
    for i in range(Value):
        List.append(int(input()))

    Ret = Difference(List)

    print("difference of smallest and largest number is : ",Ret)
if __name__ == "__main__":
    main()
