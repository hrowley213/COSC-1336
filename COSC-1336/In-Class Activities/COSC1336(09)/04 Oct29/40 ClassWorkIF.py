# Henry Rowley
# October 29, 2025
# Classwork #39
# --------------------------------
# Project Objectives
#   Learning IFs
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

    # Assign variable
    print('\tUser entry')
    value = getIntegerData('\tEnter and integer: ')
    
    # ?? Display if multiple of 5 and 7 or not
    if (value % 5 == 0 and value % 7 == 0):
        print('\tIt is multiple of 5 and 7')
    else:
        print('\tIt is not multiple of 5 and 7')

        
    # display summary

    # Display End of project
    projectEnd()

main()

# Trace: 47(value=22)>53(?T)>54>63
# Trace: 47(value=0)>53(?F)>55(?T)>56>63
# Trace: 47(value=-2)>53(?F)>55(?F)>57>58>63
