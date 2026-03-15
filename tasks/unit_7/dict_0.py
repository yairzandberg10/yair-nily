names = {"first_name": "Mariah", "last_name": "Carey", "birth_date": "27.03.1970",
         "hobbies": ["Sing", "Compose", "Act"]}

def action_dicts():
    print('hallo man')
    user_masage = """ Select an action 
    1 -> Print Marias last name to the screen. 
    2 -> Print the month Maria was born to the screen.
    3 -> Print the number of hobbies Maria has to the screen.
    4 -> Print the last hobby in Marias list of hobbies to the screen.
    5 -> Add the hobby Cooking to the end of the list of hobbies.
    6 -> Convert the date of birth type to a tuple that contains 3 numbers (day, month and year - from left to right) and print it.
    7 -> Add a new key called age that contains Marias age and display it 
    8 -> close the sistem
                  """
    while user_masage :
        user_masege = input(user_masage)
        if user_masege == "1":
            print(names["last_name"])
        if user_masege == "2":
            choice_2 = names["birth_date"]
            print(choice_2[3:5])
        if user_masege == "3":
            choice_3 = names["hobbies"]
            print(len(choice_3))
        if user_masege == "4":
            choice_4 = names["hobbies"]
            print(choice_4[-1])
        if user_masege == "5":
            choice_4.append('Cooking')
            print("The hobby of cooking was successfully added")
        if user_masege == "6":
            choise_6 = names["birth_date"]
            birth_data = (choise_6[:2], choise_6[3:5], choise_6[6:])
            print('Date of birth successfully converted to tuple')
            print(birth_data)
        if user_masege == "7":
            choice_7 = names['birth_date']
            choice_7x = choice_7[6:]
            maria_age = 2026 - int(choice_7x)
            names['age'] = maria_age
            print(names['age'])
        if user_masege == "8":
            print('the sistem had closen')
            break

print(action_dicts())



