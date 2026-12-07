#Write a program to find the minimum of three numbers.

def findMin(No1,No2,No3):
    if No1<No2 and No1 < No3:
        print("minimum number is ", No1)
    elif No2<No3 :
        print("minimum number is ", No2)
    else:
        print("minimum number is ", No3)

def main():
    Value1 = int(input("Enter the first number : "))
    Value2 = int(input("Enter the second number : "))
    Value3 = int(input("Enter the third number : "))

    
    findMin(Value1,Value2,Value3)

if __name__ == "__main__":
    main()
