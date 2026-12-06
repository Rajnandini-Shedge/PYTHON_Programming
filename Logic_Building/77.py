#. Write a program to check whether a number is a palindrome or not.
def checkPalindrome(No):
    temp = No
    Digits = 0
    Rev = 0
    while temp > 0:       
        Digits = temp % 10
        Rev = Rev*10+Digits
        temp = temp//10

    if Rev == No:
        return True
    else:
        return False
    
def main():
    Value = int(input("Enter the number : "))
    
    Ret = checkPalindrome(Value)

    if Ret == True:
        print(f"{Value} is a palinndrome number")
    else:
        print(f"{Value} is not a palinndrome number")


if __name__ == "__main__":
    main()
