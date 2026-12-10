#Write a program to check whether number is perfect number or not

def checkPerfect(No):
    Sum = 0

    for i in range(1,(No//2 )+1):
        if No % i == 0:
            Sum = Sum + i

    if Sum == No:
        return True
    else:
        return False
    
def main():
    Value = int(input("Enter the Number : "))

    Ret = checkPerfect(Value)

    if Ret == True:
        print("Perfect Number")
    else:
        print("Not aperfect Number")
    
if __name__ == "__main__":
    main()
