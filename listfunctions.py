#values = []

def arg_min(values):

    if len(values) == 0:
        raise ValueError("Empty list.")
    else:

        return values.index(min(values))

#min_pos = arg_min(values)

def find_all_positions(values,element):

    result = []

    if len(values) == 0:
        raise ValueError("Empty list.")
    else:

        for num in range(len(values)):
            if values[num] == element:
                result.append(num)
        return result

#resultList = find_all_positions(values,2)