#Accept N numbers from user and accept one another number as NO , 
# return index of last occurrence of that NO. 

def LastOcc(elements,No):

    iLast = -1

    for i in range(len(elements)):
        if elements[i] == No:
            iLast = i
    
    return iLast
        
def main():
    Value = int(input("Enter the number of elements : "))

    No = int(input("Enter the  number : "))
    List = []
    for i in range(1,Value):
        List.append(int(input()))

    Ret = LastOcc(List,No)

    if Ret == -1:
        print("Number not found : ",Ret)
    else:
        print("Last occ : ",Ret)

if __name__ == "__main__":
    main()
