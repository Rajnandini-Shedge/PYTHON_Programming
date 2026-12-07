#Write a program to find the maximum of two numbers.

def findMax(No1,No2):
    if No1>No2:
        print("maximum number is ", No1)
    else:
        print("maximum number is ", No2)

def main():
    Value1 = int(input("Enter the first number : "))
    Value2 = int(input("Enter the second number : "))

    
    findMax(Value1,Value2)

if __name__ == "__main__":
    main()
