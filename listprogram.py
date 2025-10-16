import listfunctions

values = list(map(int,input("Enter a series of integers: ").split()))
given_value = int(input("Enter a given value: "))

min_pos = listfunctions.arg_min(values)
positions = listfunctions.find_all_positions(values,given_value)

print("The smallest number is found on position", min_pos)
print("The given value is found on positions", positions)