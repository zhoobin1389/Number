#!/usr/bin/env python3
"""Generate a .vcf file of phone numbers with unique random alphanumeric names."""
import random, string, sys

ALPHABET = string.ascii_letters + string.digits

def unique_names(count, pool, length=None):
    """Generate `count` unique names from `pool`."""
    seen = set()
    out = []
    max_len = length or 10
    min_len = length or 4
    while len(out) < count:
        n = random.randint(min_len, max_len)
        name = "".join(random.choices(pool, k=n))
        if name in seen:
            continue
        seen.add(name)
        out.append(name)
    return out

def expand(start, end, prefix="+"):
    a = start.lstrip("+")
    b = end.lstrip("+")
    if len(a) != len(b):
        raise ValueError("start and end must have the same number of digits")
    if a > b:
        raise ValueError("start must be <= end")
    return [prefix + a] + [prefix + str(i) for i in range(int(a), int(b) + 1)]

def main():
    start = sys.argv[1]
    end   = sys.argv[2]
    out   = sys.argv[3] if len(sys.argv) > 3 else "contacts.vcf"
    mode  = sys.argv[4] if len(sys.argv) > 4 else "mixed"   # mixed | digits | letters
    nums  = expand(start, end)

    if mode == "digits":
        pool = string.digits
    elif mode == "letters":
        pool = string.ascii_letters
    else:
        pool = ALPHABET

    # capacity check: number of possible names must exceed contact count
    capacity = sum(len(pool) ** n for n in range(4, 11))
    if len(nums) > capacity:
        raise SystemExit(
            f"Too many contacts ({len(nums)}) for unique names in mode '{mode}' "
            f"(max ~{capacity}). Use 'mixed' mode or a wider range."
        )

    names = unique_names(len(nums), pool)

    with open(out, "w", encoding="utf-8") as f:
        for name, n in zip(names, nums):
            f.write("BEGIN:VCARD\nVERSION:3.0\n")
            f.write(f"FN:{name}\n")
            f.write(f"TEL;TYPE=CELL:{n}\n")
            f.write("END:VCARD\n")
    print(f"{len(nums)} contacts written to {out}")

if __name__ == "__main__":
    main()