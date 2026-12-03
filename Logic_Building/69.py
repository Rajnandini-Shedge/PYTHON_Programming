#. Accept N numbers from user and accept Range,
#  Display all elements from that range

def Range(elements,No1,No2):

    for i in range(len(elements)):
        if elements[i] >= No1 and elements[i]<= No2:
            print(elements[i],end=" ")
       
def main():
    Value1 = int(input("Enter the number of elements : "))
    Value2 = int(input("Enter the first number of range : "))
    Value3 =int(input("Enter the last number of range : "))
    
    No = int(input("Enter the  number : "))
    List = []
    for i in range(1,Value1):
        List.append(int(input()))

    Range(List,Value2,Value3)

if __name__ == "__main__":
    main()
