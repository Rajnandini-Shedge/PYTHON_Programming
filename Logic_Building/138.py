#Write a program which accept string from user and return 
#difference between frequency of small characters and frequency of 
#capital characters.

def Difference(Str):
    countsmall = 0
    countcapital =0
    for i in Str:
        if "a" <= i <= "z":
            countsmall = countsmall+1
        else:
            countcapital =countcapital+1

    return countsmall-countcapital

def main():

    Str = input("Enter String : ")
    Ret = Difference(Str)
    print("Difference : ",Ret)
    
if __name__ == "__main__":
    main()