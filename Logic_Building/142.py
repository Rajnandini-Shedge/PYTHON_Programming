#Write a program which accept string from user and convert it into
#upper case.

def Upper(Str):

    StrLw = Str.upper()
    print(StrLw)
    

def main():

    Str = input("Enter String : ")

    Upper(Str)

if __name__ == "__main__":
    main()