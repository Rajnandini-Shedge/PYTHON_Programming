#Write a program to calculate the power of number using loops

def calculatePower(Base,Exp):
    Power = 1

    i = 1

    while i <= Exp:
        Power = Power * Base
        i = i+1

    print(Power)

def main():
    Value1 = int(input("Enter the Base : "))
    Value2 = int(input("Enter the exponent : "))

    calculatePower(Value1,Value2)

if __name__ == "__main__":
    main()
