# Firewalla Purple — OpenVPN Server Setup

Goal: use Firewalla Purple as an OpenVPN server so you can connect to your home
network (192.168.68.x) from anywhere using the OpenVPN Connect app.

---

## Prerequisites

- Firewalla Purple running firmware 1.976 or later
- Firewalla app on your phone (iOS or Android)
- Your home router must allow UDP port 1194 outbound — see Step 3 if Firewalla
  is behind another router

---

## Step 1 — Enable OpenVPN Server on Firewalla

1. Open the **Firewalla app**.
2. Tap the **Firewalla Purple** box at the top.
3. Scroll down and tap **VPN Server**.
4. Tap **+** → choose **OpenVPN**.
5. Configure:

   | Setting | Recommended value |
   |---------|------------------|
   | Protocol | UDP |
   | Port | 1194 |
   | Encryption | AES-256-CBC |
   | Listen Interface | WAN |
   | DNS | Use Firewalla DNS |

6. Under **Access**, choose which local networks the VPN clients can reach.
   Enable **Home Network (192.168.68.0/24)** at minimum.
7. Toggle **Enable** → confirm.

Firewalla generates a `.ovpn` client profile automatically.

---

## Step 2 — Set Up DDNS (Dynamic DNS)

Your home IP is likely dynamic. Firewalla has built-in DDNS so remote clients
always find you.

1. In the Firewalla app go to **Settings** → **DDNS**.
2. Enable DDNS — Firewalla assigns you a hostname like `abcd1234.myfirewalla.com`.
3. Note that hostname; it will be embedded in the `.ovpn` file automatically.

If you prefer a custom domain (Cloudflare, DuckDNS, etc.) you can use that
instead and update the `remote` line in the `.ovpn` file later.

---

## Step 3 — Port Forwarding (only if Firewalla is behind another router)

**Skip this step** if Firewalla Purple is your main/only router.

If Firewalla is in **DHCP/Simple** mode behind a separate router:

1. Log in to your main router's admin panel.
2. Add a port-forward rule:

   | Field | Value |
   |-------|-------|
   | Protocol | UDP |
   | External port | 1194 |
   | Internal IP | Firewalla Purple's LAN IP (e.g. 192.168.1.x) |
   | Internal port | 1194 |

3. Save and apply.

---

## Step 4 — Download the Client Profile

1. In the Firewalla app, tap **VPN Server** → **OpenVPN**.
2. Tap **Download Profile** (or the share icon).
3. Send the `.ovpn` file to each device that needs to connect:
   - AirDrop / email to iPhone or Mac
   - Bluetooth / Google Drive to Android
   - USB or SCP to Steam Deck / Linux laptop
   - Email attachment to any device

**Keep the `.ovpn` file private** — it contains the private key for your VPN.

---

## Step 5 — Install OpenVPN Connect and Import Profile

### Android / iOS
1. Install **OpenVPN Connect** from Play Store or App Store.
2. Tap **+** → **Import from file** → select the `.ovpn` file.
3. Tap **Add** → **Connect**.

### Steam Deck / Linux
```bash
sudo pacman -S openvpn          # Steam Deck (Arch)
# or
sudo apt install openvpn        # Ubuntu/Debian

sudo openvpn --config ~/firewalla.ovpn
```

For a persistent systemd service:
```bash
sudo cp ~/firewalla.ovpn /etc/openvpn/client/firewalla.conf
sudo systemctl enable --now openvpn-client@firewalla
```

### Windows
1. Install **OpenVPN Connect** from openvpn.net.
2. Double-click the `.ovpn` file — it opens directly in OpenVPN Connect.
3. Click **Connect**.

### macOS
1. Install **OpenVPN Connect** from the Mac App Store or openvpn.net.
2. Drag the `.ovpn` file onto the OpenVPN Connect icon.
3. Click **Connect**.

---

## Step 6 — Verify the Connection

Once connected via VPN, you should be able to reach your home PC:

```bash
# Ping the Windows PC
ping 192.168.68.152

# SSH into the Windows PC
ssh Shekt@192.168.68.152

# Test Sunshine/Moonlight streaming
# Open Moonlight and the PC should appear automatically
```

The VPN gives you a 192.168.68.x address, so everything behaves as if you
were on the home LAN — no port forwarding tricks needed for SSH or Moonlight.

---

## Troubleshooting

| Symptom | Likely cause | Fix |
|---------|-------------|-----|
| Can't connect at all | Port 1194 UDP blocked | Check ISP/router port forwarding (Step 3) |
| Connects but can't reach LAN | Split-tunnel not covering subnet | In Firewalla app → VPN Server → Access → add 192.168.68.0/24 |
| Hostname not resolving | DDNS not propagated | Wait 5 min; or use the WAN IP directly in the `.ovpn` `remote` line |
| TLS handshake timeout | Clock skew on client | Sync system clock (`timedatectl set-ntp true` on Linux) |
| Connects but slow | Full-tunnel routing all traffic | Switch to split-tunnel in Firewalla VPN Server settings |

---

## Security Notes

- Rotate the `.ovpn` profile periodically (regenerate in Firewalla app → VPN
  Server → Revoke & Regenerate).
- Each device should get its own profile so you can revoke individual clients.
- Enable **2FA** on the Firewalla app itself (Settings → Security).
