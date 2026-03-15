answer = []

def is_greater(my_list, n):
    for num in my_list:
        if num > n:
            answer.append(num)

    return answer







result = is_greater([1, 30, 25, 60, 27, 28], 28)
print(result)

#[30, 60]