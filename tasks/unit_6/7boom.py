def seven_boom(end_number):
    boom_list = []
    for n in range(end_number + 1):
        if n % 7 == 0 or '7' in str(n):
            boom_list.append('boom')
        else:
            boom_list.append(n)
    return boom_list


print(seven_boom(18))
#['BOOM', 1, 2, 3, 4, 5, 6, 'BOOM', 8, 9, 10, 11, 12, 13, 'BOOM', 15, 16, 'BOOM']