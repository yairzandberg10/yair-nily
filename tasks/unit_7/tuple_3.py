def mult_tuple(first_tuple, second_tuple):
    all_tuples = []
    for x in first_tuple:
        for y in second_tuple:
            tup = (x, y)
            all_tuples.append(tup)
            revers_tup = tuple(reversed(tup))
            all_tuples.append(revers_tup)
    return all_tuples





first_tuple = (1, 2)
second_tuple = (4, 5)
print(mult_tuple(first_tuple, second_tuple))
#((1, 4), (4, 1), (1, 5), (5, 1), (2, 4), (4, 2), (2, 5), (5, 2)))


first_tuple = (1, 2, 3)
second_tuple = (4, 5, 6)
print(mult_tuple(first_tuple, second_tuple))
#((1, 4), (1, 5), (1, 6), (2, 4), (2, 5), (2, 6), (3, 4),
#(3, 5), (3, 6), (4, 1), (5, 1), (6, 1), (4, 2), (5, 2),
#(6, 2), (4, 3), (5, 3), (6, 3))
