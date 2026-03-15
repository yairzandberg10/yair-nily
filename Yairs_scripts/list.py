cool_trick = [1, 2, 3]
a, b, c = cool_trick
print(a)
#my code

def shift_left(my_list):
    """
    This function takes a list of 3 elements
     and returns it one step forward.
    :param my_list:This is the list before processing.
    :return:The revised list
    """
    return my_list[1:] + my_list[:1]

print(shift_left(['monkey', 2.0, 1]))

#Chat GPT's code

def shift_left(lst):
    """
    Gets a list and shifts it one place to the left.
    :param lst: list of any length
    :return: shifted list
    """
    if not lst:
        return []
    return lst[1:] + lst[:1]

print(shift_left(['monkey', 2.0, 1]))
