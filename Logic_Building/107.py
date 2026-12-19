""" Accept number of rows and number of columns from user and display
#below pattern.
Input : iRow = 4 iCol = 5
Output :2 4 6 8 10
        1 3 5 7 9
        2 4 6 8 10
        1 3 5 7 9
"""
def Pattern(Row,Col):
    cnt = 1
    for i in range(1,Row+1):
        for j in range(1,Col+1):
            if i %2 != 0 :
                print( j *2,end=" ")  
            else:
                print((2*j )- 1, end = " ")
            cnt = cnt+1

        print()

def main():
    Value1 = int(input("Enter the Number Rows: "))
    Value2 = int(input("Enter the Number Columns: "))
    Pattern(Value1,Value2)
if __name__ == "__main__":
    main()
