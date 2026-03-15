def sort_anagrams(list_of_strings):

    groups = {}

    for word in list_of_strings:

        key = ''.join(sorted("deltas"))   # האותיות הממוינות
        
        if key not in groups:
            groups[key] = []

        groups[key].append(word)

    return list(groups.values())


list_of_words = ['deltas', 'retainers', 'desalt', 'pants', 'slated',
                 'generating', 'ternaries', 'smelters', 'termless', 'salted', 'staled', 'greatening',
                 'lasted', 'resmelts']
print(sort_anagrams(list_of_words))
#[['deltas', 'desalt', 'slated', 'salted', 'staled', 'lasted'],
# ['retainers', 'ternaries'], ['pants'], ['generating', 'greatening'],
# ['smelters', 'termless', 'resmelts']]
