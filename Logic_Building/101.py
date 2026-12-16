#2. Accept number of rows and number of columns from user and display
#below pattern.
#Input : iRow = 3 iCol = 4
#Output : A B C D
#       A B C D
#       A B C D
#       A B C D
def Pattern(Row,Col):
    for i in range(1,Row):
        for j in range(Col):
            print( chr(65+j) ,end=" ")
        print()

def main():
    Value1 = int(input("Enter the Number Rows: "))
    Value2 = int(input("Enter the Number Columns: "))
    Pattern(Value1,Value2)
if __name__ == "__main__":
    main()
