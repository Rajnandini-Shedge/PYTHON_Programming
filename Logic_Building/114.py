""" Accept number of rows and number of columns from user and display
#below pattern.
Input : iRow = 6 iCol = 5
Output :
* * * * *
* @ @ @ *
* @ @ @ *
* @ @ @ *
* @ @ @ *
* * * * *
"""
def Pattern(Row,Col):
    cnt = 1
    for i in range(1,Row+1):
        for j in range(1,Col+1):
            if  i == 1 or i == Row or j==1 or j==Col :
                print( "*",end=" ")  
            else:
                print("@", end = " ")

        print()

def main():
    Value1 = int(input("Enter the Number Rows: "))
    Value2 = int(input("Enter the Number Columns: "))
    Pattern(Value1,Value2)
if __name__ == "__main__":
    main()
