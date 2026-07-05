# 💻 Group 2: Old PC (1-2GB RAM) — AntiX Installation Cheat Sheet

## Before You Start
☐ Back up important files to USB (documents, photos)
☐ Download AntiX ISO (instructor provides on USB)
☐ Have a 4GB+ USB stick ready

## Step 1: Create Bootable USB (from instructor)
```
Windows: Rufus → select ISO → USB → START
Linux:   sudo dd if=antix.iso of=/dev/sdX bs=4M
```

## Step 2: Boot from USB
1. Plug USB into old PC
2. Restart → press boot key (F12/ESC/F9)
3. Select USB → choose "Live" mode

## Step 3: Test Before Installing
☐ Desktop loaded? ✅
☐ WiFi works? (click network icon)
☐ Sound works? (click speaker)
☐ Touchpad/mouse works? ✅

## Step 4: Install AntiX (replace Windows)
1. Double-click **Install** icon on desktop
2. Language: English → Timezone: your region
3. Keyboard: US or your layout
4. **Partitioning:** Choose "Use entire disk"
   - ⚠️ This erases Windows. Your old PC will be 100% Linux.
   - Don't worry — Windows was too slow to be useful anyway.
5. Username: ________   Password: ________   (**WRITE THESE DOWN**)
6. Click Install → wait 10-15 minutes
7. Restart → remove USB when prompted

## Step 5: First Boot
☐ Login with your username/password
☐ Desktop loaded? ✅
☐ Connect to WiFi
☐ Open terminal → `sudo apt update` (if internet available)

## Your Old PC Now Runs Like New
- 200-500MB RAM used at idle (Windows used 1.5GB+)
- Boots in 30-60 seconds
- All terminal commands from the course work ✅
- Python works ✅
- LibreOffice for documents ✅

## Quick Commands Reference
```
pwd                   ls          cd folder
mkdir name            cp a b      mv a b
rm file               cat file    nano file
grep "text" file      wc -l file  python3 script.py
sudo apt install pkg  man command
```

## Power Tips for Old PCs
- Use terminal instead of file manager → saves RAM
- Close browser tabs you're not using
- Don't run many apps at once (you have 2GB)
- This PC is FAST for learning — just not for multitasking
