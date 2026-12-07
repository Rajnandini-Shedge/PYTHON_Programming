#Write a program to print the multiplication table of a number.

def printTable(No):
    for i in range(1,11):
        print(i*No,end = ' ')

def main():
    Value = int(input("Enter the number : "))

    printTable(Value)
if __name__ == "__main__":
    main()
