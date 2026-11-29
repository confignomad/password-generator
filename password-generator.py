# Password Generator: builds random passwords from selected character sets,
# with an option to include a common English word (NLTK words corpus).

import os
import secrets  # cryptographically secure (random is not safe for passwords)
from string import ascii_lowercase, ascii_uppercase, digits

from FreeSimpleGUI import (Window, Text, Spin, Checkbox, Button, Input, Image,
                           Column, popup, WINDOW_CLOSED, Menu)
from pyperclip import copy, PyperclipException

MIN_LENGTH, MAX_LENGTH = 12, 32
MIN_RANDOM_CHARS = 8          # random characters kept when a common word is included
PUNCTUATION = "!#$&*+-<=>?@_"  # reduced, shell-friendly set

_rng = secrets.SystemRandom()
_common_words = None  # loaded on first use, then cached


def get_common_words():
    """Return the cached list of 5-8 letter English words, downloading the corpus if needed."""
    global _common_words
    if _common_words is None:
        import nltk
        try:
            nltk.data.find('corpora/words')
        except LookupError:
            # nltk.download returns False (it does not raise) when it fails, e.g. offline
            if not nltk.download('words', quiet=True):
                raise ValueError("Could not download the NLTK words list.\n"
                                 "Connect to the internet once, or untick 'common word'.")
        from nltk.corpus import words
        _common_words = sorted({w.lower() for w in words.words()
                                if w.isalpha() and 5 <= len(w) <= 8})
    return _common_words


def generate_password(length, lowercase, uppercase, use_digits, use_punctuation, common_word):
    """Build a password. Raises ValueError with a user-facing message on bad input."""
    char_sets = [s for s, on in ((ascii_lowercase, lowercase), (ascii_uppercase, uppercase),
                                 (digits, use_digits), (PUNCTUATION, use_punctuation)) if on]
    if not char_sets:
        raise ValueError("Select at least one character set.")

    word = ''
    if common_word:
        max_word_len = length - MIN_RANDOM_CHARS
        candidates = [w for w in get_common_words() if len(w) <= max_word_len]
        if not candidates:
            raise ValueError(f"With 'common word' on, use a length of at least "
                             f"{MIN_RANDOM_CHARS + 5}.")
        word = secrets.choice(candidates)

    random_len = length - len(word)
    # One character from each selected set guarantees every set appears; fill the rest randomly.
    chars = [secrets.choice(s) for s in char_sets]
    all_chars = ''.join(char_sets)
    chars += [secrets.choice(all_chars) for _ in range(random_len - len(chars))]
    _rng.shuffle(chars)

    # Put the word at a random position rather than always at the end.
    pos = secrets.randbelow(len(chars) + 1)
    return ''.join(chars[:pos]) + word + ''.join(chars[pos:])


def build_window():
    logo = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logo.png')  # works from any folder
    menu_def = [['About', ['Python Libraries', 'Downloads', 'Credits']]]
    layout = [[Menu(menu_def, tearoff=False)],
              [Text("Password Length:"),
               Spin(list(range(MIN_LENGTH, MAX_LENGTH + 1)), initial_value=MIN_LENGTH,
                    size=(6, 1), key='-LENGTH-')],
              [Column([[Checkbox('Include lowercase letters', default=True, key='-LOWERCASE-')],
                       [Checkbox('Include uppercase letters', default=True, key='-UPPERCASE-')],
                       [Checkbox('Include digits', default=True, key='-DIGITS-')],
                       [Checkbox('Include punctuation', key='-PUNCTUATION-')],
                       [Checkbox('Include a common word', key='-COMMON_WORD-')]],
                      element_justification='left'),
               Image(filename=logo, key='-LOGO-', pad=(10, 0))],
              [Button('Generate Password')],
              [Input(size=(45, 1), key='-PASSWORD-', justification='left')],
              [Button('Copy to Clipboard'), Button('Clear Input Field')],
              [Text("Password Generator 2023. Developed by Ron Staples",
                    justification='center', size=(50, 1))]]
    return Window('Password Generator', layout, finalize=True)


def parse_length(raw):
    """Validate the Spin value (the box is editable, so it may hold anything)."""
    try:
        length = int(raw)
    except (TypeError, ValueError):
        raise ValueError(f"Length must be a whole number from {MIN_LENGTH} to {MAX_LENGTH}.")
    if not MIN_LENGTH <= length <= MAX_LENGTH:
        raise ValueError(f"Length must be from {MIN_LENGTH} to {MAX_LENGTH}.")
    return length


def main():
    window = build_window()
    while True:
        event, values = window.read()
        if event == WINDOW_CLOSED:
            break
        elif event == 'Generate Password':
            try:
                password = generate_password(parse_length(values['-LENGTH-']),
                                             values['-LOWERCASE-'], values['-UPPERCASE-'],
                                             values['-DIGITS-'], values['-PUNCTUATION-'],
                                             values['-COMMON_WORD-'])
            except ValueError as e:
                popup("Error", str(e))
            else:
                window['-PASSWORD-'].update(password)
        elif event == 'Copy to Clipboard':
            try:
                copy(values['-PASSWORD-'])
            except PyperclipException:
                popup("Error", "Clipboard not available.\n"
                               "On Linux, install xclip or xsel.")
        elif event == 'Clear Input Field':
            window['-PASSWORD-'].update('')
        elif event == 'Python Libraries':
            popup('Python Libraries', 'This program uses the following Python libraries:\n'
                                      'FreeSimpleGUI\npyperclip\nnltk')
        elif event == 'Downloads':
            popup('Downloads', "The 'common word' option uses NLTK's words list.\n"
                               "If it isn't installed, it is downloaded once on first use.")
        elif event == 'Credits':
            popup('Credits', 'This program was generated with the assistance of OpenAI\'s ChatGPT.')
    window.close()


if __name__ == '__main__':
    main()
