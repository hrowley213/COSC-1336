# Henry Rowley
# October 27, 2025
# Classwork #25
# --------------------------------
# Project Objectives
#   Learning the basics of Python
# --------------------------------

# This function will display the start of project
def projectStart():
    print("-" * 60)
    print("\tStart of project")
    print("\tWritten by Henry")
    print("\tLearning basics of Python")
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
    sideOne = float(input("\tLength of side one: "))
    sideTwo = float(input("\tLength of side two: "))
    sideThree = float(input("\tLength of side three: "))

    # Adding the three sides to get perimeter
    perimeterTriangle = sideOne + sideTwo + sideThree

    # display summary
    print('\n')
    print('-' * 60)
    print('\tSummary')
    print('-' * 60)
    print("\tPerimeter of triangle: ", format(perimeterTriangle, ".2f"))
    
    # Display End of project
    projectEnd()
    
main()

# Trace: 45>23>25>10>11>12>13>14>15>28>29>30>33>36>37>38>39>40>43>18>19>20>21>46
