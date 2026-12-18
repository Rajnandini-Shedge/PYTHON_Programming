"""2. Accept number of rows and number of columns from user and display
#below pattern.
Input : iRow = 3 iCol = 5
Output : A A A A A
        B B B B B
        C C C C C
"""
def Pattern(Row,Col):
    for i in range(Row):
        for j in range(Col):
            print( chr(65+i) ,end=" ")
        print()

def main():
    Value1 = int(input("Enter the Number Rows: "))
    Value2 = int(input("Enter the Number Columns: "))
    Pattern(Value1,Value2)
if __name__ == "__main__":
    main()
