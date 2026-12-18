""" Accept number of rows and number of columns from user and display
#below pattern.
Input : iRow = 3 iCol = 4
Output : 1 2 3 4
         5 6 7 8
         9 10 11 12
"""
def Pattern(Row,Col):
    cnt = 1
    for i in range(Row,0,-1):
        for j in range(Col):
            print( cnt ,end=" ")    
            cnt = cnt+1
        print()

def main():
    Value1 = int(input("Enter the Number Rows: "))
    Value2 = int(input("Enter the Number Columns: "))
    Pattern(Value1,Value2)
if __name__ == "__main__":
    main()
