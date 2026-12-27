#Write a program which accept string from user and count number of 
#capital characters.
def CountCapital(Str):
    count = 0

    for i in Str:
        if "A" <= i <= "Z":
            count = count+1

    return count

def main():

    Str = input("Enter String")
    Ret = CountCapital(Str)
    print("Number of capital letters : ",Ret)

if __name__ == "__main__":
    main()