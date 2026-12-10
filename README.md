# Password Strength Checker

A Python program that rates a password as Weak, Moderate, or Strong and tells the user how to improve it. The password is hidden as you type, and the program never stores or prints it.

## Run

1. Install Python 3.
2. Run `python3 checker.py`.
3. Type a password when prompted. Nothing will show on screen as you type. Press Enter when done.

Use a made-up password when testing. Don't enter one you actually use.

## How it works

The program runs six checks. Each passed check adds 1 to the score (out of 6):

1. At least 12 characters long
2. Contains an uppercase letter
3. Contains a lowercase letter
4. Contains a digit
5. Contains a special character (a space counts)
6. Is not on a list of common weak passwords (case-insensitive)

Each failed check prints a tip explaining how to improve the password.

## Ratings

- **Weak:** the password is on the weak list, or the score is 3 or lower
- **Moderate:** score of 4
- **Strong:** score of 5 or 6

The weak-list check comes first, so a common password like `Password789!` is rated Weak even though it passes the other checks.

## Design choices

- **12-character minimum:** NIST guidance sets 8 characters as the minimum, and 15 when a password is the only login step. I chose 12 as a middle ground.
- **Spaces count as special characters:** this allows passphrases.
- **Hidden input:** the password is read with getpass so it can't be