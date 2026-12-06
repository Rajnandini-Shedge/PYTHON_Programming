#Write a program to find the sum of digits of a number.

def SumOfDigits(No):

    Digits = 0
    Sum = 0
    while No > 0:       
        Digits = No % 10
        Sum = Digits + Sum
        No = No//10
    print(Sum)
    
def main():
    Value = int(input("Enter the number : "))
    
    SumOfDigits(Value)

if __name__ == "__main__":
    main()
