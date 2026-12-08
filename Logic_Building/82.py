#Write a program to check whether given year is leap year or not

def checkLeapYear(year):

    if year% 4 == 0 and year % 100 != 0 or year % 400 == 0:
        return True
    else:
        return False
def main():
    Value = int(input("Enter the year : "))

    Ret = checkLeapYear(Value)

    if Ret == True:
        print(f"{Value} Is Leap Year")
    else:
        print(f"{Value} Is not a leap year")

if __name__ == "__main__":
    main()
