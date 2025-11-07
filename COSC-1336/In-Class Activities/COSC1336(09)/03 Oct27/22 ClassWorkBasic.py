# Henry Rowley
# October 27, 2025
# Classwork #22
# --------------------------------
# Project Objectives
#   Learning the basics of Python
# --------------------------------

# This function will display the start of project
def projectStart():
    print("-" * 60)
    print("\tStart of project")
    print("\tWritten by Henry")
    print("\tLearning basics of python")
    print("-" * 60)

# This function will display the end of project
def projectEnd():
    print('\n')
    print('-' * 60)
    print('\tEnd of project')
    
def main():
    # Display start of project
    projectStart()

    # Assign variable
    print('\tUser entry')
    myWage = float(input('\tEnter your wage: ')) # string is converted to integer

    # display summary
    print('\n')
    print('-' * 60)
    print('\tSummary')
    print('-' * 60)
    print('\tName is: ', lastName)
    
    # Display End of project
    projectEnd()
    
main()

# Trace: 
