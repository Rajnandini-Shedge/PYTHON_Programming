#Write a program which accept string from user and toggle the case.

def Toggle(Str):
    for i in Str:
        if "A" <= i <="Z":
            print(i.lower(),end=" ")
        elif "a" <= i <= "z":
            print(i.upper(),end=" ")
        else:
            print(i,end=" ")
    

def main():

    Str = input("Enter String : ")

    Toggle(Str)

if __name__ == "__main__":
    main()