# Accept N numbers from user and display all
#such numbers which contains 3 digits in it. 


def Display(elements):

    Digits = 0
    i = 0

    while i < len(elements):
        temp = elements[i]

        while temp>0:
            Digits = temp % 10
            if Digits == 3:
                print(elements[i] , end = " ")
                break
            temp = temp//10
        i = i+1


 
    
def main():
    Value = int(input("Enter the number of elemnents : "))
    List = []
    for i in range(Value):
        List.append(int(input()))

    Display(List)

if __name__ == "__main__":
    main()
