"""Generate the UID-dependent band order and transmission rate."""

import argparse


MASK = (1 << 32) - 1
MULTIPLIER = 147883721
INCREMENT = 305663417


def band_plan(uid: int) -> tuple[list[int], float]:
    """Return the shuffled 1-based bands and transmission period in milliseconds."""
    if not 0 <= uid <= MASK:
        raise ValueError("UID must be an unsigned 32-bit integer")

    state = uid

    def next_u32() -> int:
        nonlocal state
        old_state = state
        state = (old_state * MULTIPLIER + INCREMENT) & MASK
        scrambled = old_state ^ (old_state >> 16)
        scrambled = (scrambled * MULTIPLIER) & MASK
        return scrambled ^ (scrambled >> 16)

    bands = list(range(1, 81))
    for i in range(79, 0, -1):
        j = next_u32() % (i + 1)
        bands[i], bands[j] = bands[j], bands[i]

    period_ms = 20.0 + 5.0 * next_u32() / MASK
    return bands, period_ms


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("uid", help="32-bit UID prefixed with 0x or 0b")
    args = parser.parse_args()
    try:
        if any(char.isspace() for char in args.uid):
            raise ValueError("UID must not contain whitespace")
        value = args.uid.replace("_", "")
        if not value.lower().startswith(("0x", "0b")):
            raise ValueError("UID must start with 0x or 0b")
        uid = int(value, 0)
        bands, period_ms = band_plan(uid)
    except ValueError as exc:
        parser.error(str(exc))

    print(f"UID: 0x{uid:08X}")
    print(f"Transmission period: {period_ms:.3f} ms")
    print(f"Transmission frequency: {1000 / period_ms:.3f} Hz")
    print("Shuffled band order (band: center frequency in MHz):")
    for index, band in enumerate(bands, 1):
        print(f"{index:2}: {band:2}  {2401 + band} MHz")
    print(f"Bind band 22 (2423 MHz) is at position {bands.index(22) + 1}; "
          "after binding, start there and wrap around.")


if __name__ == "__main__":
    main()
