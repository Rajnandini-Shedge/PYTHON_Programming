""" Accept number of rows and number of columns from user and display
#below pattern.
Input : iRow = 4 iCol = 4
Output :* * * *
        * * * #
        * * # #
        * # # #
"""
def Pattern(Row,Col):
    cnt = 1
    for i in range(1,Row+1):
        for j in range(Col,0,-1):
            if i < j or i == j :
                print( "*",end=" ")  
            else:
                print("#", end = " ")
            cnt = cnt+1

        print()

def main():
    Value1 = int(input("Enter the Number Rows: "))
    Value2 = int(input("Enter the Number Columns: "))
    Pattern(Value1,Value2)
if __name__ == "__main__":
    main()
