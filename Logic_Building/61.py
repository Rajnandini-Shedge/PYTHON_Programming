#. Accept N numbers from user and return frequency of even numbers. 

def CountEven(elements):

    Even = 0


    for element in elements:
        if element % 2 == 0:
            Even = Even+ 1

    return Even



def main():
    Value = int(input("Enter the number : "))
    List = []
    for i in range(Value):
        List.append(int(input()))

    Ret = int(CountEven(List))

    print("Frequency of even numbers is : ",Ret)

if __name__ == "__main__":
    main()
