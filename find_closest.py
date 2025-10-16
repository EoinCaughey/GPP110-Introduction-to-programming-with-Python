
series = list(map(int, input("Input a series of integers, separated by spaces: ").split()))

target = int(input("Enter the target value: "))
   
closest = series[0]
minimumDifference = abs(closest - target)
    
for number in series:
        
        difference = abs(number - target)

        if minimumDifference > difference:

            closest = number
            minimumDifference = difference

print("Closest: ",closest)
