# Secure Password Generator

Generate random passwords with Python's secrets module and configurable character groups.

## Quick start

Use Python 3.12 or later. This project uses only the Python standard library. These examples use the Windows Python launcher. On Linux and macOS, replace `py` with `python3`.

```powershell
git clone https://github.com/yaswantpandey/secure-password-generator.git
cd secure-password-generator
py password_generator.py --length 20 --count 3 --exclude-ambiguous
py password_generator.py --length 12 --no-symbols
```

The first command prints three 20-character passwords. The second omits punctuation. Every enabled group contributes at least one character. `--exclude-ambiguous` removes `I`, `l`, `1`, `O`, `0` and `o`.

## Working with the results

The terminal displays the generated passwords. Keep output out of shared logs. The entropy figure is an estimate based on the alphabet and length.

## Tests

Run the tests from the repository root.

```powershell
py -B -m unittest discover -v
```
