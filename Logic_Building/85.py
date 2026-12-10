# Write a program to find the largest digit in a given number

def findlargestdigit(No):
    Digit = 0
    no1 = 0
    while No != 0:
        Digit = No % 10    
        no1 = Digit
        No = No // 10

def main():
    Value = int(input("Enter the Number : "))

    findlargestdigit(Value)

    pass
if __name__ == "__main__":
    main()
