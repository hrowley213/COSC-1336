# Henry Rowley
# October 27, 2025
# Classwork #26
# --------------------------------
# Project Objectives
#   Find the Gross Pay
#   Users will enter hours worked and wage
#   Gross Pay = wage times hours worked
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
    print('\n')
    print('-' * 60)
    print('\tSummary of Gross Pay')
    print('-' * 60)
    print('\tThe Gross Pay is $', format(grossPay, ".2f"), sep = "")
    
    # Display End of project
    projectEnd()
    
main()

# Trace: 45>23>25>10>11>12>13>14>15>28>29>30>33>36>37>38>39>40>43>18>19>20>21>46
