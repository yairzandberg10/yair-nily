def count_chars(magic_str):
    magic_dict = {}
    for char in magic_str:
        magic_dict[char] = magic_str.count(char)
    return magic_dict

magic_str = "abra cadabra"
print(count_chars(magic_str))
#{'a': 5, 'b': 2, 'r': 2, 'c': 1, 'd': 1}
