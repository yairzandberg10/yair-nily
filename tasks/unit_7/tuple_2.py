def sort_prices(list_of_tuples):
    list_of_tuples = sorted(list_of_tuples, key=lambda tup: tup[1], reverse=True)
    return list_of_tuples





products = [('milk', '5.5'), ('candy', '2.5'), ('bread', '9.0')]
print(sort_prices(products))
#[('bread', '9.0'), ('milk', '5.5'), ('candy', '2.5')]‏
    