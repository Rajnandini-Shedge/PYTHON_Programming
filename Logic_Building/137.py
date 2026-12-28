#Write a program which accept string from user and count number of 
#small characters.

def CountSmall(Str):
    count = 0

    for i in Str:
        if "a" <= i <= "z":
            count = count+1

    return count

def main():

    Str = input("Enter String : ")
    Ret = CountSmall(Str)
    print("Number of capital letters : ",Ret)
    
if __name__ == "__main__":
    main()