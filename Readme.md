# Synx

Synx is a long range remote control protocol optimised for robotics. It uses frequency hopping in the 2.4 GHz band, optimised for Australian legality.

## Features
 - Control Signals
 - Logged Values
 - Reciever Advertised Settings
 - ~45 Hz Update rate
 - Supports multiple recievers per transmitter (though only one can log and advertise settings)

Current implementations are targeted at the SX1280 chip using LoRa.

## Protocol calculators
Run `python band_order.py 0x47885663` to show the shuffled band order,
center frequencies, transmission period (to 3 decimal places), and transmission frequency.
The UID must be prefixed with `0x` for hexadecimal or `0b` for binary.

Run `python packet_crc.py 0x47885663 0x01_00_00_00_00_00_00_00_00_00_00_00_00_00`
to calculate the CRC. Supply either the 14 bytes before the CRC or a complete
16-byte packet; for a complete packet the existing CRC is compared. The UID
and packet must each be prefixed with `0x` for hexadecimal or `0b` for binary.
Use `0x0` for the UID of bind requests.