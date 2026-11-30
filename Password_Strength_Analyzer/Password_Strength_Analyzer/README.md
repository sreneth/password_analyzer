# Password Strength Analyzer

## Task analysis
Build a tool that evaluates user-entered passwords and gives actionable feedback.

### Requirements taken from the task screenshot
- Check password length.
- Check complexity.
- Check uniqueness.
- Suggest stronger password alternatives.
- Optional: integrate a database to prevent reuse of old passwords.
- Learning outcome: password security and basic cryptography concepts.

### Scope of this starter project
This version is a local Python command-line tool. It:
1. Evaluates length, character variety, and repeated-character patterns.
2. Gives a strength rating and specific improvement suggestions.
3. Generates a random stronger alternative.
4. Does not save, transmit, or log the password.

The optional password-history database is intentionally not included. Storing passwords in plaintext would be unsafe; a real implementation should use a carefully designed, salted password-hashing scheme and should never store recoverable passwords.

## Run
Requires Python 3.10 or newer.

```bash
python password_analyzer.py
```

Run the tests:

```bash
python -m unittest
```

## Important security note
This is an educational checker, not a guarantee that a password is secure. Avoid entering real passwords into tools you do not trust. The generated alternative is displayed locally and is not stored.
