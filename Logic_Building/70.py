# Accept N numbers from user and return product of all odd elements
def Product(elements):

    Prod = 1

    for i in range(len(elements)):
        if elements[i]%2 != 0 :
            Prod = elements[i] * Prod

    return Prod 
    
        
def main():
    Value1 = int(input("Enter the number of elements : "))
    
    No = int(input("Enter the  number : "))
    List = []
    for i in range(1,Value1):
        List.append(int(input()))

    Ret = Product(List)

    print("Product of odd number in list : ",Ret)

if __name__ == "__main__":
    main()
