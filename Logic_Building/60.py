# Accept N numbers from user and display all such elements which are multiples of 11. 

def Display(elements):

    for element in elements:
        if element% 11 == 0:
            print(element , end = " ")


def main():
    Value = int(input("Enter the number of elements : "))
    List = []
    for i in range(Value):
        List.append(int(input()))

    Display(List)

if __name__ == "__main__":
    main()
