import random
HANGMAN_ASCII_ART = r"""Welcome to the game Hangman
    _    _

   | |  | |
   | |__| | __ _ _ __   __ _ _ __ ___   __ _ _ __
   |  __  |/ _` | '_ \ / _` | '_ ` _ \ / _` | '_ \
   | |  | | (_| | | | | (_| | | | | | | (_| | | | |
   |_|  |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                        __/ |
                       |___/
"""
attempts_num = random.randint(1, 10)

picture_1 = "    x-------x"


picture_2 = """    x-------x
    |
    |
    |
    |
    |"""


picture_3 = """    x-------x
    |       |
    |       0
    |
    |
    |"""


picture_4 = """    x-------x
    |       |
    |       0
    |       |
    |
    |"""


picture_5 = """    x-------x
    |       |
    |       0
    |      /|\\
    |
    |"""


picture_6 = """    x-------x
    |       |
    |       0
    |      /|\\
    |      /
    |"""


picture_7 = """    x-------x
    |       |
    |       0
    |      /|\\
    |      / \\
    |"""
if __name__ == "__main__":
    print(f"The number of attempts is  {attempts_num}")
    print(picture_1)
    print(picture_2)
    print(picture_3)
    print(picture_4)
    print(picture_5)
    print(picture_6)
    print(picture_7)

