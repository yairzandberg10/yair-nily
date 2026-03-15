def are_lists_equal(list1, list2):
    """
    Check if two lists are equal, ignoring order and duplicates.

    Args:
        list1 (list): First list to compare.
        list2 (list): Second list to compare.

    Returns:
        bool: True if both lists contain the same elements, False otherwise.
    """
    return sorted(list1) == sorted(list2)

list1 = [0.6, 1, 2, 3]
list2 = [3, 2, 0.6, 1]
list3 = [9, 0, 5, 10.5]
print(are_lists_equal(list1, list2))
print(are_lists_equal(list1, list3))

def longest(my_list):
    """
    Find the longest string in a list of strings.

    Args:
        my_list (list): List of strings.

    Returns:
        str: The longest string in the list.
    """
    if not my_list:
        return None
    return max(my_list, key=len)

