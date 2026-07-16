# PC Connection Info

Source: burninater69/steam-deck-routing-for-moonlight — docs/project_notes.md

## Windows PC

| Detail | Value |
|--------|-------|
| Local IP | `192.168.68.152` |
| Fallback IP | `192.168.68.246` |
| MAC address | `34:5A:60:7C:0C:2D` |
| Username | `Shekt` |
| SSH command | `ssh Shekt@192.168.68.152` |

## Wake-on-LAN

Wake the PC with `scripts/wake_pc.py`. **Run it from a device on the same local
network** (Steam Deck, phone, another LAN machine) — a magic packet is a LAN
broadcast and cannot be sent from a cloud session.

```bash
python3 scripts/wake_pc.py          # uses MAC 34:5A:60:7C:0C:2D, broadcast 192.168.68.255
```

For remote (off-LAN) wake, use Tailscale's Wake-on-LAN feature or a router that
can send the magic packet from inside the LAN. Ensure WoL is enabled in the PC's
BIOS/UEFI and NIC power settings ("Allow this device to wake the computer").

## SSH Prerequisites (Windows)

Enable OpenSSH Server if not already active:

```powershell
# Run as Admin
Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0
Start-Service sshd
Set-Service -Name sshd -StartupType Automatic
```

## Key Paths

| Item | Path |
|------|------|
| Python | `C:\Users\Shekt\AppData\Local\Programs\Python\Python312\pythonw.exe` |
| Sunshine | `D:\Sunshine\` |
| Sunshine config | `D:\Sunshine\config\sunshine.conf` |
| Mic routing scripts | `C:\mic-routing\` |

## Audio Device IDs

| Device | ID |
|--------|-----|
| Focusrite USB Audio (default output) | `{0.0.0.00000000}.{ac33f7b7-4f8c-4059-9c5a-f4cfa0765d63}` |
| CABLE Input (VB-Audio Virtual Cable) | `{0.0.0.00000000}.{74cee145-4ecd-45ec-b990-d36657bbb08b}` |
| Steam Streaming Speakers | `{0.0.0.00000000}.{64d0dcad-7719-454e-bbe3-b1a29799a826}` |
| Steam Streaming Microphone | `{0.0.0.00000000}.{6830aafb-69b5-4f69-a08b-5660b8aa6619}` |

## Reaching the PC from Cloud (Claude Code Web Sessions)

The PC is on a local LAN (192.168.68.x) and not reachable from cloud sessions directly.
Options to enable remote access:

1. **Tailscale** (recommended) — install on PC, get a stable Tailscale IP, use that IP here
2. **ngrok TCP tunnel** — `ngrok tcp 22` on the PC, use the forwarded address
3. **Router port forwarding** — forward external port → `192.168.68.152:22`
