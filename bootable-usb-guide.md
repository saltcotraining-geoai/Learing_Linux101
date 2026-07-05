# Bootable USB Guide (For Instructors)

This guide is for the instructor to prepare bootable Linux USBs for the class.

## Overview

Each student needs a USB stick (4GB minimum, 8GB recommended) that can boot Linux. The USB will have **persistent storage**, so student work is saved between sessions.

## Step 1 — Choose a Distribution

For low-resource laptops (2-4GB RAM, any storage):

| Distro | ISO Size | RAM Min | Best For |
|--------|----------|---------|----------|
| **AntiX** | ~700 MB | 256 MB | Overall balance — full Debian, lightweight |
| **Puppy Linux** | ~300 MB | 512 MB | Very old laptops (1GB RAM) |
| **Lubuntu** | ~2 GB | 1 GB | Students who want Windows-like experience |

**Recommendation: AntiX** — best for teaching. Includes terminal, file manager, browser.

## Step 2 — Download (on a machine with internet)

```
AntiX:  https://antixlinux.com/download/
Puppy:  http://puppylinux.com/
Lubuntu: https://lubuntu.net/downloads/
```

## Step 3 — Write to USB

### On Windows (Rufus — portable, no install)
1. Download Rufus portable from https://rufus.ie/
2. Plug in USB
3. Open Rufus → Select ISO → Select USB → START
4. Wait 5-10 minutes

### On Linux (dd)
```bash
lsblk                          # Find USB device (sdb, sdc)
sudo dd if=antix.iso of=/dev/sdX bs=4M status=progress
```

## Step 4 — Set Up Persistence (AntiX)

When you first boot from the USB:
1. At the boot menu, press **F2**
2. Set **persistent save size** to 1024 MB
3. Boot normally

After this, all student work is saved to the USB automatically.

## Step 5 — Copy Course Materials

After booting, copy the `Learning_Linux101/` folder to the student's home:

```bash
# The USB will auto-mount under /media/
cp -r /media/usb/ Learning_Linux101 ~/
```

Or put the files on a separate USB data stick.

## Step 6 — Offline Package Cache (Optional)

On a machine with internet:

```bash
# Install QGIS and dependencies for offline use
sudo apt update
sudo apt install --download-only qgis python3

# Copy packages to USB
mkdir -p /media/usb/packages
cp /var/cache/apt/archives/*.deb /media/usb/packages/
```

In class, students install from USB:

```bash
sudo dpkg -i /media/usb/packages/*.deb
```

## Boot Menu Keys (Print for Students)

| Brand | Boot Menu Key |
|-------|--------------|
| Lenovo | F12 |
| Dell | F12 |
| HP | F9 |
| Acer | F12 |
| Asus | ESC |
| Samsung | F2 or F10 |
| Toshiba | F12 |
| Generic | F12, ESC, or F2 |

**If USB doesn't boot:** Enter BIOS (F2/DEL) → Disable Secure Boot → Set USB first.

## QGIS AppImage (Simplest Offline Install)

Download the QGIS AppImage (one file, no install) from a machine with internet:

```
https://qgis.org/en/site/forusers/download.html
```

Save to USB. In class:

```bash
chmod +x QGIS-*.AppImage
./QGIS-*.AppImage
```

No installation needed. Runs on any Linux.
