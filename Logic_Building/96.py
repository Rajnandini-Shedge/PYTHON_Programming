#1. Accept number of rows and number of columns from user and display
#below pattern.
#Input : iRow = 4 iCol = 3
#Output : * * *
#         * * *
#         * * *
#         * * *


def Pattern(Row,Col):
    for i in range(Row):
        for j in range(Col):
            print("*", end = " " )
        print()

def main():
    Value1 = int(input("Enter the Number Rows: "))
    Value2 = int(input("Enter the Number Columns: "))
    Pattern(Value1,Value2)
if __name__ == "__main__":
    main()
