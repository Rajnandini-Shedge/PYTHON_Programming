#2. Accept number of rows and number of columns from user and display
#below pattern.
#Input : iRow = 3 iCol = 4
#Output : 1 1 1 1
#        2 2 2 2
#        3 3 3 3
#        4 4 4 4
def Pattern(Row,Col):
    for i in range(1,Row):
        for j in range(Col):
            print( i ,end=" ")
        print()

def main():
    Value1 = int(input("Enter the Number Rows: "))
    Value2 = int(input("Enter the Number Columns: "))
    Pattern(Value1,Value2)
if __name__ == "__main__":
    main()
