#Write a program which accept string from user and convert it into
#lower case.

def Lower(Str):

    StrLw = Str.lower()
    print(StrLw)
    

def main():

    Str = input("Enter String : ")

    Lower(Str)

if __name__ == "__main__":
    main()