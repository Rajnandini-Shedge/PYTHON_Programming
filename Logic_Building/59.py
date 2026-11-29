# Accept N numbers from user and 
# display all such elements which are divisible by 3 and 5. 

def Display(elements):

    for element in elements:
        if element% 3 == 0  and element % 5 == 0:
            print(element , end = " ")


def main():
    Value = int(input("Enter the number of elements: "))
    List = []
    for i in range(Value):
        List.append(int(input()))

    Display(List)

if __name__ == "__main__":
    main()
