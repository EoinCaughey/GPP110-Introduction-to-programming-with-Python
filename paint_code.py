
black = 0
white = 1
green = 2
blue = 3
red = 4

matt = 0
glossy = 1

input = int(input('Enter paint code: '))

colourChecker = int(input / 10)

if int(input / 10) == input / 10:
    finishChecker = 0
elif (input / 10) - 0.1 == int(input / 10):
    finishChecker = 1
else:
    finishChecker = 2

match colourChecker:
    case 0:
        print('Color: black')
    case 10:
        print('Color: white')
    case 20:
        print('Color: green')
    case 30:
        print('Color: blue')
    case 40:
        print('Color: red')
    case _:
        print('Color code unknown')
        
match finishChecker:
    case 0:
        print('Finish: matt')
    case 1:
        print('Finish: glossy')
    case _:
        print('Finish code unknown')
        