# Henry Rowley
# November 3, 2025
# Classwork #67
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
    value = float(input(prompt))

    return value

# This function will get the user's entry for an integer
def getIntegerData(prompt):

    while (True):
        try:
            value = int(input(prompt))

            return value

        except ValueError:
            print('\tMade mistake')

# This function will get the user's entry of string
def getStringData(prompt):
    value = input(prompt)

    return value

def main():
    # Display start of project
    projectStart()

    value = getIntegerData('\tEnter an integer: ')

    print('\tEntered: ', value)
    
    # Display End of project
    projectEnd()

main()

# Trace: 51(2)>53(T)>54(23)>53(T)>54(-23)>53(T)>54(-999)
