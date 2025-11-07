# Henry Rowley
# November 5, 2025
# Classwork #77
# --------------------------------
# Project Objectives
#   Learning Loops
# --------------------------------

# This function will display the start of project
def projectStart():
    print("-" * 60)
    print("\tStart of project")
    print("\tWritten by Henry")
    print("\tLearning Loops")
    print("-" * 60)

# This function will display the end of project
def projectEnd():
    print('\n')
    print('-' * 60)
    print('\tEnd of project')

# This function will get the user's entry for a float
def getFloatData(prompt):

    while (True):
        try:
            value = float(input(prompt))

            return value

        except ValueError:
            print('\t\tError MSG! Non numbers entered')

# This function will get the user's entry for an integer
def getIntegerData(prompt):

    while (True):
        try:
            value = int(input(prompt))

            if (value >= 1 and value <= 5):
                return value
            else:
                print('\t\tError MSG! Enter values between 1 and 5')

        except ValueError:
            print('\t\tError MSG! Non numbers entered')

# This function will get the user's entry of string
def getStringData(prompt):
    value = input(prompt).lstrip(' ')

    return value

# This function will get a char input
def getCharData(prompt):

    while (True):
        value = input(prompt)

        value = value.upper()

        if (value in ['B', 'C', 'X']):
            return value
        else:
            print('\t\tError MSG! Enter Y or N')

# This function will display a menu
def mainMenu():
    print('-' * 60)
    print('\tAlly Baba Booger Shop')
    print('-' * 60)
    print('B       Booger Burger')
    print('C       Chicken Buger')
    print('X       Exit')
    print('-' * 60)
    
def main():
    # Display start of project
    projectStart()

    while (True):
        mainMenu()

        name = getStringData('\tEnter your name: ')

        print('\tMy name is: ', name)
        
    # Display End of project
    projectEnd()

main()

# Trace: 
