
# Example Packets
Below are some example packets to clarify the meaning of Packets.md

Packet fields are given in binary, underscores(_) represent byte boundaries.
For repeated whole bytes, `00000000` × 7 means seven consecutive zero bytes;
each repetition represents one complete byte.

The UID for the given packets is 0x47885663

# Control Signal Packet
This is the most common packet for the transmitter to send the reciever, requesting Logged Values from the reciever.

| Field | Binary | Meaning |
|-------|--------|---------|
| Command | 0000 | Send Control Signals |
| Request | 0001_ | Send Logged Values |
| Left X | 10101100_1010 | 2762 |
| Left Y | 0011_01110101 | 885 |
| Left Trigger | 11000010_1111 | 3119 |
| Right X | 0100_10011100 | 1180 |
| Right Y | 11101000_0011 | 3715 |
| Right Trigger | 0001_11101010 | 490 |
| Reserved | 000000 | |
| Left Bumper | 0 | Released |
| Right Bumper | 1_ | Pressed |
| Reserved | 00000000 × 3 | Three zero bytes |
| CRC | 11100111_11010000 | 0xE7D0 |

Full packet (hex): `0x01_AC_A3_75_C2_F4_9C_E8_31_EA_01_00_00_00_E7_D0`

# Logged Values Packet
The receiver reports Vbat as 12.0 V (IEEE 754 binary16) and requests control
signals. For this example, indices 1 and 2 are receiver-specific values: an
unsigned byte and an IEEE 754 binary32 float, respectively. Their types are
not encoded in this packet. Unused bytes are filled with 0xFF.

| Field | Binary | Meaning |
|-------|--------|---------|
| Command | 0001 | Send Logged Values |
| Request | 0000_ | Send Control Signals |
| Value size | 01 | 2 bytes |
| Value index | 000000_ | 0 (Vbat) |
| Value | 01001010_00000000_ | 12.0 V |
| Value size | 00 | 1 byte |
| Value index | 000001_ | 1 |
| Value | 00101010_ | 42 |
| Value size | 10 | 4 bytes |
| Value index | 000010_ | 2 |
| Value | 01000001_11001000_00000000_00000000_ | 25.0 |
| Fill | 11111111 × 3 | 3 unused bytes |
| CRC | 00001111_11101000 | 0x0FE8 |

Full packet (hex): `0x10_40_4A_00_01_2A_82_41_C8_00_00_FF_FF_FF_0F_E8`

# Bind Request Packet
The transmitter requests binding with telemetry enabled. The UID in the packet is
0x47885663, but the UID prepended for the CRC is 0x00000000 for a bind request.

| Field | Binary | Meaning |
|-------|--------|---------|
| Command | 0011 | Bind Request/Accept |
| Request | 0011_ | Bind Request/Accept |
| Protocol version | 00000001_ | 1 |
| UID | 01000111_10001000_01010110_01100011_ | 0x47885663 |
| Reserved | 000000 | |
| Telemetry | 1 | Enabled |
| Accept/Request | 0_ | Request |
| Reserved | 00000000 × 7 | Seven zero bytes |
| CRC | 11100111_10001000 | 0xE788 |

Full packet (hex): `0x33_01_47_88_56_63_02_00_00_00_00_00_00_00_E7_88`

# Bind Accept Packet
The receiver accepts the preceding request. The CRC uses the bound UID
0x47885663.

| Field | Binary | Meaning |
|-------|--------|---------|
| Command | 0011 | Bind Request/Accept |
| Request | 0011_ | Bind Request/Accept |
| Protocol version | 00000001_ | 1 |
| UID | 01000111_10001000_01010110_01100011_ | 0x47885663 |
| Reserved | 000000 | |
| Telemetry | 1 | Enabled |
| Accept/Request | 1_ | Accept |
| Reserved | 00000000 × 7 | Seven zero bytes |
| CRC | 11100111_10101000 | 0xE7A8 |

Full packet (hex): `0x33_01_47_88_56_63_03_00_00_00_00_00_00_00_E7_A8`

# Get Setting Value Request
The transmitter requests setting 0, the read-only setting count.

| Field | Binary | Meaning |
|-------|--------|---------|
| Command | 0110 | Get Setting Value |
| Request | 0110_ | Get Setting Value |
| Value size | 00 | 1 byte |
| Setting index | 000000_ | 0 (Setting Count) |
| Reserved | 0000000 | |
| Request? | 1_ | Request |
| Value | 00000000_ | Zero-filled for a request |
| Reserved | 00000000 × 10 | Ten zero bytes |
| CRC | 10111100_00111010 | 0xBC3A |

Full packet (hex): `0x66_00_01_00_00_00_00_00_00_00_00_00_00_00_BC_3A`