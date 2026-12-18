""" Accept number of rows and number of columns from user and display
#below pattern.
Input : iRow = 4 iCol = 5
Output : 4 4 4 4 4
3 3 3 3 3
2 2 2 2 2
1 1 1 1 1
"""
def Pattern(Row,Col):
    for i in range(Row,0,-1):
        for j in range(Col):
            print( i ,end=" ")
        print()

def main():
    Value1 = int(input("Enter the Number Rows: "))
    Value2 = int(input("Enter the Number Columns: "))
    Pattern(Value1,Value2)
if __name__ == "__main__":
    main()
