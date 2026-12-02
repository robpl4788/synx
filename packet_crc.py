"""Calculate CRC-16/IBM-3740 for a UID and a Synx packet."""

import argparse
import binascii


def parse_value(value: str) -> tuple[str, int]:
    """Return normalized digits and base, accepting underscores."""
    if any(char.isspace() for char in value):
        raise ValueError("input must not contain whitespace")
    digits = value.replace("_", "")
    if digits.lower().startswith("0x"):
        base = 16
        digits = digits[2:]
    elif digits.lower().startswith("0b"):
        base, digits = 2, digits[2:]
    else:
        raise ValueError("input must start with 0x or 0b")
    allowed = "0123456789abcdef" if base == 16 else "01"
    if not digits or any(char not in allowed for char in digits.lower()):
        raise ValueError("expected hexadecimal or binary digits")
    return digits, base


def parse_uid(value: str) -> int:
    digits, base = parse_value(value)
    uid = int(digits, base)
    if uid > 0xFFFFFFFF:
        raise ValueError("UID must fit in 32 bits")
    return uid


def parse_packet(value: str) -> bytes:
    digits, base = parse_value(value)
    widths = (28, 32) if base == 16 else (112, 128)
    if len(digits) not in widths:
        raise ValueError("packet must contain 14 bytes without CRC or 16 bytes with CRC")
    return int(digits, base).to_bytes(len(digits) // (2 if base == 16 else 8), "big")


def packet_crc(uid: int, packet: bytes) -> int:
    """Calculate CRC over the big-endian UID and packet excluding its CRC."""
    if not 0 <= uid <= 0xFFFFFFFF:
        raise ValueError("UID must be an unsigned 32-bit integer")
    if len(packet) not in (14, 16):
        raise ValueError("packet must contain 14 bytes without CRC or 16 bytes with CRC")
    data = packet[:14]
    return binascii.crc_hqx(uid.to_bytes(4, "big") + data, 0xFFFF)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("uid", help="UID prefixed with 0x or 0b")
    parser.add_argument("packet", help="14-byte packet data or full 16-byte packet, prefixed with 0x or 0b")
    args = parser.parse_args()
    try:
        uid = parse_uid(args.uid)
        packet = parse_packet(args.packet)
        crc = packet_crc(uid, packet)
    except ValueError as exc:
        parser.error(str(exc))

    print(f"CRC: 0x{crc:04X} ({crc:016b})")
    if len(packet) == 16:
        supplied = int.from_bytes(packet[14:], "big")
        print(f"Packet CRC: 0x{supplied:04X} "
              f"({'match' if supplied == crc else 'mismatch'})")


if __name__ == "__main__":
    main()
