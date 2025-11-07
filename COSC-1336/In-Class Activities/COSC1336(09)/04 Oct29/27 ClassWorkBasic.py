# Henry Rowley
# October 29, 2025
# Classwork #27
# --------------------------------
# Project Objectives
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
    
def main():
    # Display start of project
    projectStart()

    # Assign variable
    print('\tUser entry')
    hoursWorked = float(input('\tHow many hours did you work? '))
    wage = float(input('\tWhat is your wage? $'))
    
    # Multiplying hours worked
    grossPay = hoursWorked * wage

    # display summary
    displaySummary(grossPay)
    
    # Display End of project
    projectEnd()

# This function will display the summary
def displaySummary(grossPay):
    print('\n')
    print('-' * 60)
    print('\tSummary of Gross Pay')
    print('-' * 60)
    print('\tThe Gross Pay is $', format(grossPay, ".2f"), sep = "")
main()

# Trace: 45>23>25>10>11>12>13>14>15>28>29>30>33>36>37>38>39>40>43>18>19>20>21>46
