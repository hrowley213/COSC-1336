# Henry Rowley
# November 5, 2025
# Classwork #88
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

            if (value >= 1 and value <= 5):
                return value
            else:
                print('\t\tError MSG! Enter values between 1 and 5')

        except ValueError:
            print('\t\tError MSG! Non numbers entered')

# This function will get the user's entry of string
def getStringData(prompt):
    value = input(prompt).strip(' ')

    return value

# This function will get a char input
def getCharData(prompt):

    while (True):
        value = input(prompt)

        value = value.upper()

        if (value in ['B', 'C', 'X']):
            return value
        else:
            print('\t\tError MSG! Enter Y or N')

def main():
    # Display start of project
    projectStart()

    # count of numbers
    # sum the numbers
    countNumbers = 0
    sumNumbers = 0
    averageNumbers = 0

    # object (variable names that assigns the file)
    try:
        fileRead = open('data1.txt', 'r')
        for line in fileRead:
            line = line.strip('\n').strip(' ')
            
            try:
                value = int(line) # line to an integer

                print('\tThe value is: ', value)

                countNumbers = countNumbers + 1 # increment
                sumNumbers = sumNumbers + value
                
                
            except ValueError:
                continue
            
        fileRead.close()
        print('\tCount of Numbers: ', countNumbers)
        print('\tSum of Numbers: ', sumNumbers)

        if (countNumbers == 0):
            print('\tNo data!')
        else:
            averageNumbers = sumNumbers/countNumbers # Calculate average
            print('\tAverage of Numbers: ', format(averageNumbers, '.2f'))

    except FileNotFoundError:
        print('\t\tError MSG! File is here')
              
    # Display End of project
    projectEnd()

main()

# Trace: 
