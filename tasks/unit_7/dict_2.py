
try:
    def inverse_dict(course_dict):
        old_keys, old_values = zip(*course_dict.items())
        sorted(old_keys)
        sorted(old_values)
        for key in old_keys:
            if key in old_keys:
                old_keys.remove(key)
        course_dict = dict(zip(old_values, old_keys))
        return course_dict


    course_dict = {'I': 3, 'love': 3, 'self.py!': 2}
    inverse_dict(course_dict)
    #{3: ['I', 'love'], 2: ['self.py!']}

except:
    def inverse_dict(course_dict):
        new_dict = {}
        for key, value in course_dict.items():
            new_dict.setdefault(value, []).append(key)
        for val_list in new_dict.values():
            val_list.sort()

        return new_dict


    course_dict = {'I': 3, 'love': 3, 'self.py!': 2}
    print(inverse_dict(course_dict))
    # פלט: {3: ['I', 'love'], 2: ['self.py!']}