# 🖥️ Group 3: Decent PC (4GB+) — Dual Boot Checklist

## What You'll Have
```
Startup menu:    Windows    or    Linux
Hard drive:    [Windows] [Linux]
```

## Before You Start
☐ Back up important files (documents, photos, projects)
☐ Download Linux ISO (Lubuntu or Xubuntu recommended)
☐ Have a 4GB+ USB stick
☐ Have 25GB+ free space on your hard drive

## Step 1: Create Bootable USB
```
Rufus (Windows): Select ISO → USB → START
dd (Linux):      sudo dd if=iso of=/dev/sdX bs=4M
```

## Step 2: Shrink Windows to Make Space
1. Boot into Windows
2. Right-click Start → **Disk Management**
3. Right-click C: → **Shrink Volume**
4. Enter: **25600** (25GB) or **51200** (50GB) or **102400** (100GB)
5. Click Shrink → unallocated space appears
6. Shut down Windows

## Step 3: Boot from USB
1. Plug USB → restart
2. Press boot key (F12/ESC/F9)
3. Select USB → choose "Try" or "Live"

## Step 4: Start Installer
- Find "Install [Distro]" icon on desktop
- Language → Location → Keyboard → Username/Password
- **Partitioning:** Choose **"Install alongside Windows"**
- Drag slider to set Linux space
- Click Install → wait 10-15 min

## Step 5: After Installation
☐ Restart → **Boot menu appears**
☐ Choose Linux → login
☐ Connect to WiFi
☐ Open terminal:
   ```
   sudo apt update && sudo apt upgrade
   ```
☐ Verify Windows boots:
   Restart → choose Windows at boot menu

## Step 6: Install QGIS
```
sudo apt install qgis
```
Or use AppImage from instructor's USB.

## Weekly Practice Routine
| Day | What to do |
|-----|-----------|
| Boot into Linux daily | Make it your default. Only boot Windows when you must. |
| Practice terminal | 15 min of pwd, ls, cd, grep every session |
| Open QGIS once | Load stations.csv, explore the map |
| Write one Python script | Start with hello.py, build up | 

## What You Can Run (4GB+ RAM)
✅ Terminal + Python + QGIS all at once
✅ LibreOffice + Firefox + terminal simultaneously
✅ QGIS with moderate datasets
✅ PyQGIS scripts

## Power Tips
- Use workspaces: terminal on 1, browser on 2, QGIS on 3
- Learn Ctrl+Alt+Arrow to switch workspaces
- Your machine can handle the full course
- You're the only group that gets QGIS — use it!
