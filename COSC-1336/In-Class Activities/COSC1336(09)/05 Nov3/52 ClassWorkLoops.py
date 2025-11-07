# Henry Rowley
# November 3, 2025
# Classwork #52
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

    # enter integer until -999
    # -999 is called SENTINEL
    # Check before loop
    # Pre_read & inside loop update-read

#   Pre-read before loop
    value = getIntegerData("\tEnter an integer. -999 will terminate: ")

    while (value != -999):
        
        # Update Loop
        value = getIntegerData("\tEnter an integer. -999 will terminate: ")

        
    # Display End of project
    projectEnd()

main()

# Trace: 
