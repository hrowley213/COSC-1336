# Henry Rowley
# November 3, 2025
# Classwork #47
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

    # display all even numbers between 1 and 20
    # set of numbers 1 and 20
    # sub set

    stopWatch = 1

    while (stopWatch <= 20): # SET

        # get subset
        if (stopWatch % 2 == 0):
           print (stopWatch, '\tI am Henry')

        stopWatch = stopWatch + 1 #increment

        
    # Display End of project
    projectEnd()

main()

# Trace: 
