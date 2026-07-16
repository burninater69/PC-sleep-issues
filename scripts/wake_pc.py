#!/usr/bin/env python3
"""Send a Wake-on-LAN magic packet to the Windows PC.

Run this from a device that is ON THE SAME LOCAL NETWORK as the PC
(e.g. the Steam Deck, a phone, or another machine on the 192.168.68.x Wi-Fi).
A magic packet is a Layer-2 broadcast and will NOT route across the internet
from a cloud session.

Usage:
    python3 wake_pc.py                       # use defaults below
    python3 wake_pc.py --mac AA:BB:CC:DD:EE:FF
    python3 wake_pc.py --broadcast 192.168.68.255 --port 9
"""
import argparse
import socket
import struct
import sys

# Defaults for Shekt's Windows PC (see docs/connection_info.md)
DEFAULT_MAC = "34:5A:60:7C:0C:2D"
DEFAULT_BROADCAST = "192.168.68.255"  # broadcast for the 192.168.68.x /24 LAN
DEFAULT_PORT = 9  # WoL is conventionally sent to UDP port 9 (or 7)


def build_magic_packet(mac: str) -> bytes:
    """Build a WoL magic packet: 6x 0xFF followed by the MAC repeated 16 times."""
    clean = mac.replace(":", "").replace("-", "").replace(".", "").strip()
    if len(clean) != 12:
        raise ValueError(f"Invalid MAC address: {mac!r}")
    mac_bytes = bytes.fromhex(clean)
    return b"\xff" * 6 + mac_bytes * 16


def send_magic_packet(mac: str, broadcast: str, port: int) -> None:
    packet = build_magic_packet(mac)
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        sock.sendto(packet, (broadcast, port))
    print(f"Magic packet sent to {mac} via {broadcast}:{port} ({len(packet)} bytes)")


def main() -> int:
    parser = argparse.ArgumentParser(description="Send a Wake-on-LAN magic packet.")
    parser.add_argument("--mac", default=DEFAULT_MAC, help="target MAC address")
    parser.add_argument("--broadcast", default=DEFAULT_BROADCAST, help="broadcast address")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help="UDP port (7 or 9)")
    args = parser.parse_args()
    try:
        send_magic_packet(args.mac, args.broadcast, args.port)
    except OSError as exc:
        print(f"Failed to send packet: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
