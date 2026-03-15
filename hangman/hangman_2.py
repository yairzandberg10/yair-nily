from hangman_1 import attempts_num,HANGMAN_ASCII_ART

def main():
    # 1. קודם כל מציגים את הפתיח (חוויית משתמש נכונה)
    print(HANGMAN_ASCII_ART)

    # 2. מציגים את מספר הניסיונות המקסימלי
    print(f"Total attempts allowed: {attempts_num}")

    # 3. מבקשים קלט פעם אחת בלבד
    player_guess = input("Please enter your guess: ").lower()

    # 4. מציגים את התוצאה
    print(f"Your current guess is: {player_guess}")


# החסימה שמונעת מהקוד לרוץ בטעות בזמן import
if __name__ == "__main__":
    main()