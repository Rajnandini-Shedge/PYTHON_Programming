#Accept number from user and display below pattern.

def Pattern(No):
    for i in range(No):
        print(chr(65+i) , end = " ")
    
def main():
    Value = int(input("Enter the Number : "))
    Pattern(Value)
if __name__ == "__main__":
    main()
