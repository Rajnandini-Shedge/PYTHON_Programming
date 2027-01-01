#Write a program which accept string from user and display only
#digits from that string.
def DisplayDigits(Str):
    for i in Str:
        if "A" <= i <="Z":
            continue
        elif "a" <= i <= "z":
            continue
        else:
            print(i,end=" ")
    

def main():

    Str = input("Enter String : ")

    DisplayDigits(Str)

if __name__ == "__main__":
    main()