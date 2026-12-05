# Accept N numbers from user and display summation of digits of each number. 


def DigitSum(elements):

    Digits = 0
    i = 0
    
    while i < len(elements):
        temp = elements[i]
        Sum=0 
        while temp>0:       
            Digits = temp % 10
            Sum = Digits + Sum
            temp = temp//10
        print(Sum,end=" ")
            
        i = i+1 
    
def main():
    Value = int(input("Enter the number of elemnents : "))
    List = []
    for i in range(Value):
        List.append(int(input()))

    DigitSum(List)

if __name__ == "__main__":
    main()
