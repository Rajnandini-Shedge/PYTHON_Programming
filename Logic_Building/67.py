#Accept N numbers from user and accept one another number as NO , 
# return index of first occurrence of that NO. 

def FirstOcc(elements,No):

    ifirst = -1

    for i in range(len(elements)):
        if elements[i] == No:
            ifirst = i 
            break
    
    return ifirst
        
def main():
    Value = int(input("Enter the number of elements : "))

    No = int(input("Enter the  number : "))
    List = []
    for i in range(1,Value):
        List.append(int(input()))

    Ret = FirstOcc(List,No)

    if Ret == -1:
        print("Number not found : ",Ret)
    else:
        print("First Occ : ",Ret)

if __name__ == "__main__":
    main()
