# Henry Rowley
# November 3, 2025
# Classwork #50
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

    # display all numberrs between 1 and 50 which are multiple of 5 and 7

    counter = 1

    while (counter <= 50): # SET

        # get subset
        if (counter % 5 == 0) and counter % 7 == 0):
           print(counter, '\tI am Henry')

        counter = counter + 1 #increment

        
    # Display End of project
    projectEnd()

main()

# Trace: 
