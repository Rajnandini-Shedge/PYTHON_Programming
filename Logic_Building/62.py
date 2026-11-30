# Accept N numbers from user and return difference between frequency of even number and odd numbers.

def FreqDiff(elements):

    CountEven = 0
    CountOdd = 0

    for element in elements:
        if element % 2 == 0:
            CountEven = CountEven+1
        else:
            CountOdd = CountOdd+1

    return CountEven -CountOdd

def main():
    Value = int(input("Enter the number : "))
    List = []
    for i in range(Value):
        List.append(int(input()))

    Ret = int(FreqDiff(List))

    print("Difference of Odd and even numbers frequecy is : ",Ret)

if __name__ == "__main__":
    main()
