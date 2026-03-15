def hangman_word():
    word = input('Insert a word: ')
    word_output = ''
    for letter in word:
        word_output += '_ '
    return word_output.strip()


if __name__ == "__main__":
    result = hangman_word()
    print(result)
