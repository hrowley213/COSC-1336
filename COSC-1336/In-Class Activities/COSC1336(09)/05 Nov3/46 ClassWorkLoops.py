# Henry Rowley
# November 3, 2025
# Classwork #44
# --------------------------------
# Project Objectives
#   Learning Loops
# --------------------------------

# This function will display the start of project
def projectStart():
    print("-" * 60)
    print("\tStart of project")
    print("\tWritten by Henry")
    print("\tFind the Gross Pay")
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
    value = int(input(prompt))

    return value

# This function will get the user's entry of string
def getStringData(prompt):
    value = input(prompt)

    return value

def main():
    # Display start of project
    projectStart()

    # wLoop
    # stopt watch set 0
    # everytime i loop, i increment the stop

    stopWatch = 5

    while (stopWatch <= 20):
        print (stopWatch, '\tI am Henry')

        stopWatch = stopWatch + 1 #increment

        
    # Display End of project
    projectEnd()

main()

# Trace: 
