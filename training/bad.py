def format_list(list_of_values):
    """
    This function takes only the even terms and the last term
    :param list_of_values:defines the even terms in a function
    :return:The paired members and also the last member
    """
    revised_list = list_of_values[::2]
    return f"{', '.join(revised_list)}, and {list_of_values[-1]}"

print(format_list(["hydrogen", "helium", "lithium", "beryllium", "boron", "magnesium"]))

def extend_list_x(list_x, list_y):
    list_x[0:0] = list_y
    return list_x

AAAA = input()
