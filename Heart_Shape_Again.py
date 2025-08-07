#In here im going design Heart Shape pattern

class Main:
    def function_01(self):

        for row in range(6):
            for column in range(7):
                if row == 0 and column % 3 != 0:
                    print("* ",end="")
                elif row == 1 and column % 3 == 0:
                    print("* ",end="")
                elif row - column == 2 or row + column == 8:
                    print("* ",end="")
                else:
                    print(" ",end=" ")
            print()

class Main_01:
    myObject = Main()
    myObject.function_01()
    
