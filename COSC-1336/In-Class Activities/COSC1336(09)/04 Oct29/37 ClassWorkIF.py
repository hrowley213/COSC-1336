# Henry Rowley
# October 29, 2025
# Classwork #37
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
    
    # ??
    # Display if the value is more than 0,
    # or value is equal to 0,
    # otherwise not more than 0
    if (value > 0):
        print('\tThe value is greater than 0')
    elif (value == 0):
        print('\tThe value is equal to 0')
    else:
        print('\tThe value is less than 0')
    
    # display summary

    # Display End of project
    projectEnd()

main()

# Trace: 47(value=22)>53(?T)>54>63
# Trace: 47(value=0)>53(?F)>55(?T)>56>63
# Trace: 47(value=-2)>53(?F)>55(?F)>57>58>63
