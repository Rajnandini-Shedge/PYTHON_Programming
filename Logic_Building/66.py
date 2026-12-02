# Accept N numbers from user and accept one another number as NO ,
#check whether NO is present or not.
def Check(elements,No):

    for element in elements:
        if element == No:
            return True

    return False


def main():
    Value = int(input("Enter the number of elements : "))

    No = int(input("Enter the  number : "))
    List = []
    for i in range(Value):
        List.append(int(input()))

    Ret = Check(List,No)

    print(Ret)

if __name__ == "__main__":
    main()
