# Henry Rowley
# November 3, 2025
# Classwork #54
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
    value = int(input(prompt))

    return value

# This function will get the user's entry of string
def getStringData(prompt):
    value = input(prompt)

    return value

def main():
    # Display start of project
    projectStart()

    # enter integers until 0
    # display how many numbers entered

    counter = 0 # sets the stopwatch

#   Pre-read before loop
    value = getIntegerData("\tEnter an integer. 0 will terminate: ")

    while (value != 0):

        counter = counter + 1 # increment by 1
        
        # Update Loop
        value = getIntegerData("\tEnter an integer. 0 will terminate: ")

    print('\tNumber of value entered: ', counter)


    # Display End of project
    projectEnd()

main()

# Trace: 
