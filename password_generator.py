"""Secure password generator (CLI).

Uses the `secrets` module (CSPRNG), not `random`, so output is suitable for real passwords.
"""
import argparse
import math
import secrets
import string

AMBIGUOUS = set("Il1O0o")
SYMBOLS = "!@#$%^&*()-_=+[]{};:,.<>?/"


def build_pools(lower, upper, digits, symbols, exclude_ambiguous):
    pools = []
    if lower:
        pools.append(string.ascii_lowercase)
    if upper:
        pools.append(string.ascii_uppercase)
    if digits:
        pools.append(string.digits)
    if symbols:
        pools.append(SYMBOLS)
    if exclude_ambiguous:
        pools = ["".join(c for c in p if c not in AMBIGUOUS) for p in pools]
    if not pools:
        raise ValueError("Select at least one character set.")
    return pools


def generate_password(length=16, lower=True, upper=True, digits=True,
                      symbols=True, exclude_ambiguous=False):
    pools = build_pools(lower, upper, digits, symbols, exclude_ambiguous)
    if length < len(pools):
        raise ValueError(f"Length must be at least {len(pools)} for the selected sets.")
    # Guarantee one char from each selected set, fill the rest from the combined pool.
    chars = [secrets.choice(p) for p in pools]
    alphabet = "".join(pools)
    chars += [secrets.choice(alphabet) for _ in range(length - len(chars))]
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def entropy_bits(password_length, alphabet_size):
    return password_length * math.log2(alphabet_size)


def strength_label(bits):
    if bits < 40:
        return "Weak"
    if bits < 60:
        return "Moderate"
    if bits < 80:
        return "Strong"
    return "Very strong"


def main():
    parser = argparse.ArgumentParser(description="Generate secure random passwords.")
    parser.add_argument("-l", "--length", type=int, default=16, help="Password length (default 16)")
    parser.add_argument("-n", "--count", type=int, default=1, help="Number of passwords (default 1)")
    parser.add_argument("--no-lower", action="store_true", help="Exclude lowercase letters")
    parser.add_argument("--no-upper", action="store_true", help="Exclude uppercase letters")
    parser.add_argument("--no-digits", action="store_true", help="Exclude digits")
    parser.add_argument("--no-symbols", action="store_true", help="Exclude symbols")
    parser.add_argument("--exclude-ambiguous", action="store_true", help="Exclude look-alike chars (Il1O0o)")
    args = parser.parse_args()
    if args.count < 1:
        parser.error("Count must be positive.")

    opts = dict(lower=not args.no_lower, upper=not args.no_upper, digits=not args.no_digits,
                symbols=not args.no_symbols, exclude_ambiguous=args.exclude_ambiguous)
    try:
        alphabet_size = len("".join(build_pools(**opts)))
        for _ in range(args.count):
            print(generate_password(args.length, **opts))
    except ValueError as e:
        parser.error(str(e))

    bits = entropy_bits(args.length, alphabet_size)
    print(f"\nEntropy: {bits:.1f} bits ({strength_label(bits)})")


if __name__ == "__main__":
    main()
