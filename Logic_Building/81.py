#Write a program to print the multiplication table of a number.

def checkPrime(No):
    prime = True
    for i in range(2,No//2+1):
        if  No % i == 0 :
            prime = False

    return prime

def main():
    Value = int(input("Enter the number : "))

    Ret = checkPrime(Value)

    if Ret == False:
        print("Is not prime")
    else:
        print("Is Prime")

if __name__ == "__main__":
    main()
