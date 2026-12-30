#Write a program which accept string from user and display it inn 
#reverse order.

def Reverse(Str):

    StrRev= Str[::-1]
    print(StrRev)

def main():

    Str = input("Enter String : ")
    Reverse(Str)
    
if __name__ == "__main__":
    main()