# Password Generator

> **Version 1.1.0**

A small desktop app that generates strong random passwords. Pick a length (12–32), choose which
character sets to include, optionally mix in a common English word to make it easier to remember,
and copy the result to the clipboard with one click. Passwords are generated with Python's
`secrets` module (cryptographically secure) and are never saved or logged.

## Application Screenshot

![Password Generator](docs/screenshot.png)

## Features

- **Length:** 12 to 32 characters
- **Character sets:** lowercase, uppercase, digits and punctuation (a reduced, shell-friendly set: `!#$&*+-<=>?@_`)
- **Every selected set is used:** each password contains at least one character from every ticked set
- **Common word:** optionally includes a 5–8 letter English word from the NLTK `words` corpus at a
  random position, always keeping at least 8 random characters (so it needs a length of 13 or more)
- **Copy to Clipboard** and **Clear** buttons
- **About** menu listing libraries, downloads and credits

## Prerequisites

- Python 3.9 or newer
- Git (needed to **clone**; not needed to run already-downloaded code)
- Third-party packages, installed from `requirements.txt`:
  - [FreeSimpleGUI](https://pypi.org/project/FreeSimpleGUI/): GUI (LGPL fork of PySimpleGUI 4, no license key)
  - [pyperclip](https://pypi.org/project/pyperclip/): copy to clipboard
  - [nltk](https://pypi.org/project/nltk/): word list for the common-word option
- **Internet on first use of the common-word option:** NLTK downloads its `words` list once and
  caches it. Nothing else in the app uses the network.

## Get the code

**SSH:**

```bash
git clone git@github.com:confignomad/password-generator.git
cd password-generator
```

**HTTPS alternative:**

```bash
git clone https://github.com/confignomad/password-generator.git
cd password-generator
```

## Install and run — Linux Bash (Debian/Ubuntu)

```bash
sudo apt install python3-venv python3-tk xclip
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python password-generator.py
```

`python3-tk` provides the Tkinter GUI toolkit, and `xclip` is needed by pyperclip for
**Copy to Clipboard**. Without `xclip`, the app shows a "Clipboard not available" message
instead of copying.

## Install and run — Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe password-generator.py
```

**Expected:** the Password Generator window opens. Click **Generate Password** to fill the field.

Use `py`, not `python`, to create the environment. On many Windows installs `python` is a
Microsoft Store shortcut that prints *"Python was not found"*. Running the virtual environment's
interpreter directly also avoids any PowerShell execution-policy change.

**VS Code / Sublime Text:** select `.venv\Scripts\python.exe` as the interpreter
(VS Code: **Ctrl+Shift+P → Python: Select Interpreter**). Otherwise the editor uses your global
Python, which won't have the packages installed and fails with `ModuleNotFoundError`.

## Project structure

```text
password-generator/
├── password-generator.py   # application: GUI and password generation
├── README.md               # project and usage documentation
├── requirements.txt        # third-party dependencies
├── LICENSE                 # MIT license
├── .gitignore              # excludes venv, caches, editor settings and old versions
├── logo.png                # logo shown in the app window
├── logo.svg                # logo source artwork
└── docs/
    └── screenshot.png      # image shown above
```

## Tips

- Leave **punctuation** on for the strongest passwords; turn it off for systems that reject symbols.
- The common-word option makes a password easier to type, but a word is more guessable than
  random characters. Use a longer length when it's on.
- Clear the field and your clipboard when you're done. The app doesn't clear the clipboard for you.

## Credits
* **Concept, Design & Testing:** Ron Staples
* **Built With:** Claude AI

## License

[MIT](LICENSE): free to use, modify and distribute, with attribution and no warranty.
