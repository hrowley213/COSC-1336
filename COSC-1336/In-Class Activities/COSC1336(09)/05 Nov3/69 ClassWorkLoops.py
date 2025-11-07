# Henry Rowley
# November 3, 2025
# Classwork #69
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

            return value

        except ValueError:
            print('\t\tError MSG! Non numbers entered')

# This function will get the user's entry of string
def getStringData(prompt):
    value = input(prompt)

    return value

def main():
    # Display start of project
    projectStart()

    value = getFloatData('\tEnter an Float: ')

    print('\tEntered: ', value)
    
    # Display End of project
    projectEnd()

main()

# Trace: 
