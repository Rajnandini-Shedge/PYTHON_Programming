#Write a program which accept string from user and check whether 
#it contains vowels in it or not.\

def ChkVowel(Str):

    for i in Str:
        if (i == "a" or i == "e" or i == "i" or i == "o" or i == "u" or i == "A"
        or i == "E" or i == "I" or i=="O" or i == "U") :
            return True
        
    return False

def main():

    Str = input("Enter String : ")
    Ret = ChkVowel(Str)

    if Ret == True:
        print("Vowel is present")
    else:
        print("Vowel is absent")  
        
if __name__ == "__main__":
    main()