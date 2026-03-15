def numbers_letters_count(my_str):
    digits = 0
    chars = ''
    for char in my_str:
        if char.isdigit():
            digits += 1
        if not char.isdigit():
            chars += char
    count = [digits,len(chars)]
    return count

print(numbers_letters_count("Python 3.6.3"))
#[3, 9]