# Accept N numbers from user and return difference between
#summation of even elements and summation of odd elements. 


def CountDiff(elements):

    CountEven = 0
    CountOdd = 0


    for element in elements:
        if element % 2 == 0:
            CountEven = CountEven+element
        else:
            CountOdd = CountOdd+element

    return CountEven -CountOdd



def main():
    Value = int(input("Enter the number of elements: "))
    List = []
    for i in range(Value):
        List.append(int(input()))

    Ret = int(CountDiff(List))

    print("Difference of Odd and even numbers is : ",Ret)

if __name__ == "__main__":
    main()
