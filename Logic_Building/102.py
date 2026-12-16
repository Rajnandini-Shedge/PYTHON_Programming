"""2. Accept number of rows and number of columns from user and display
#below pattern.
#Input : iRow = 4 iCol = 4
#Output :       A B C D
                a b c d
                A B C D
                a b c d"""
def Pattern(Row,Col):
    for i in range(Row):
        for j in range(Col):
            if i%2 != 0:
                print( chr(97+j) ,end=" ")
            else:
                print( chr(65+j) ,end=" ")
        print()

def main():
    Value1 = int(input("Enter the Number Rows: "))
    Value2 = int(input("Enter the Number Columns: "))
    Pattern(Value1,Value2)
if __name__ == "__main__":
    main()
