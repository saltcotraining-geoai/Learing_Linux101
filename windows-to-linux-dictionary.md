# Windows → Linux Dictionary

**For students and professionals transitioning from Windows to Linux on limited hardware.**

---

## Desktop & Daily Use

| You know this in Windows... | ...here it is in Linux (AntiX / XFCE) |
|----------------------------|--------------------------------------|
| Start Menu | **Menu button** (bottom-left) |
| Taskbar | **Panel** (bottom bar) |
| System Tray (clock, volume, WiFi) | **System Tray** (bottom-right) |
| Desktop / My Computer | **File Manager** (looks like a filing cabinet) |
| This PC → C: drive | **File System** → `/` (root, no C: or D:) |
| My Documents | `/home/student/Documents` |
| Desktop folder | `/home/student/Desktop` |
| Downloads folder | `/home/student/Downloads` |
| Recycle Bin | **Trash** (in the file manager sidebar) |
| Control Panel | **Settings / Control Center** (in the menu) |
| Task Manager (Ctrl+Alt+Del) | **Task Manager** → `xfce4-taskmanager` or `top` in terminal |
| File Explorer (Win+E) | **File Manager** (icon on panel) |
| Run dialog (Win+R) | **Alt+F2** (type command and press Enter) |
| Search (Win key, type) | **Menu → type** to search applications |
| Screenshot (Win+PrintScrn) | **Print Screen** (opens screenshot tool) |
| Multiple monitors | **Workspaces** (click numbers in panel) |
| Sleep / Shutdown | **Menu → Logout → Shutdown or Suspend** |
| Lock screen (Win+L) | Menu → Lock Screen, or `xflock4` |

---

## File Manager Actions

| Windows | Linux (File Manager) |
|---------|---------------------|
| Right-click → New → Folder | Right-click → Create New → Folder |
| Right-click → Rename (F2) | Right-click → Rename (F2) |
| Ctrl+C / Ctrl+V | Ctrl+C / Ctrl+V (**same!**) |
| Delete → Recycle Bin | Delete key or Right-click → Move to Trash |
| Shift+Delete (permanent) | Shift+Delete (**same!**) |
| Properties (right-click) | Properties (right-click) |
| Select all (Ctrl+A) | Ctrl+A (**same!**) |
| Undo (Ctrl+Z) | Ctrl+Z (**same!**) |
| View → Details | View → List or Details |
| Sort by Name/Size/Date | Click column headers (**same!**) |
| Show hidden files | Ctrl+H (**same!**) |
| Search / Search box | Ctrl+F or search icon |
| Extract ZIP/RAR | Right-click → Extract Here |
| Create ZIP | Right-click → Compress |

---

## Installing Software

| Windows | Linux (AntiX / Debian-based) |
|---------|------------------------------|
| Download .exe from website | **Use the package manager instead** |
| Double-click .exe to install | `sudo apt install program-name` |
| Search for software in browser | `apt search keyword` or Synaptic (GUI) |
| Install from Microsoft Store | **Synaptic Package Manager** (Menu → System) |
| Update software | `sudo apt update && sudo apt upgrade` |
| Uninstall from Settings | `sudo apt remove program-name` |
| Portable apps (no install) | **AppImage** files (download, chmod +x, run) |
| CD/DVD to install | USB stick or AppImage (CDs are obsolete) |
| No internet? Can't install | **Offline method:** `sudo dpkg -i /usb/packages/*.deb` |

**Golden rule:** Do NOT search the web for Linux software. First check the repository with `apt search` or Synaptic. 90% of what you need is already there.

---

## Common Programs: Windows → Linux

| Task | Windows | Linux (Free / Open Source) |
|------|---------|---------------------------|
| Web browsing | Chrome / Edge | **Firefox** (pre-installed) |
| Office documents | Microsoft Word | **LibreOffice Writer** |
| Spreadsheets | Microsoft Excel | **LibreOffice Calc** |
| Presentations | Microsoft PowerPoint | **LibreOffice Impress** |
| PDF reader | Adobe Reader | **Document Viewer** (pre-installed) |
| Text editing | Notepad | **Mousepad** or **Geany** |
| Code editing | Notepad++ | **Geany** or **VS Code** |
| Image viewing | Photos app | **Ristretto** |
| Image editing | Photoshop | **GIMP** |
| Video player | VLC | **VLC** (install with `sudo apt install vlc`) |
| Music player | Windows Media Player | **Audacious** |
| Screenshot | Snipping Tool | **Screenshot tool** (Print Screen key) |
| Screen recording | OBS / Xbox Game Bar | **Kazam** (`sudo apt install kazam`) |
| File compression | WinRAR / 7-Zip | **File Roller** (right-click → Extract) |
| Email | Outlook | **Thunderbird** |
| GIS | ArcGIS | **QGIS** |
| Data analysis | Excel / SPSS | **Python + Pandas / R + RStudio** |
| Diagramming | Visio | **Draw.io / LibreOffice Draw** |

---

## Terminal Commands vs Windows

| You want to... | In Windows (CMD / PowerShell) | In Linux (Terminal) |
|---------------|-------------------------------|---------------------|
| See where you are | `cd` | `pwd` |
| List files | `dir` | `ls` |
| List files with details | `dir` | `ls -la` |
| Change directory | `cd folder` | `cd folder` (**same!**) |
| Go up one level | `cd ..` | `cd ..` (**same!**) |
| Go to home | `cd %userprofile%` | `cd ~` or just `cd` |
| Create directory | `mkdir folder` | `mkdir folder` (**same!**) |
| Create nested dirs | `mkdir a\b\c` | `mkdir -p a/b/c` |
| Copy file | `copy a b` | `cp a b` |
| Move/rename file | `move a b` | `mv a b` |
| Delete file | `del file` | `rm file` |
| Delete folder | `rmdir /s folder` | `rm -r folder` |
| View file contents | `type file.txt` | `cat file.txt` |
| Search in file | `findstr "text" file` | `grep "text" file` |
| Search recursively | `findstr /s "text" *` | `grep -r "text" .` |
| Redirect output to file | `>` | `>` (**same!**) |
| Append to file | `>>` | `>>` (**same!**) |
| Pipe to another command | `\|` | `\|` (**same!**) |
| Clear screen | `cls` | `Ctrl+L` or `clear` |
| Cancel command | Ctrl+C | Ctrl+C (**same!**) |
| Command history | Up/Down arrows | Up/Down arrows (**same!**) |
| Tab completion | Tab | Tab (**same!**) |
| Run as admin | Right-click → Run as admin | `sudo command` |
| Show help | `command /?` | `man command` or `command --help` |
| Check IP address | `ipconfig` | `ip a` |
| Check disk space | `wmic logicaldisk get size,freespace` | `df -h` |
| Check memory | `systeminfo` | `free -h` |
| Who am I? | `whoami` | `whoami` (**same!**) |

---

## The Three Stages of Transition

### Stage 1: Try (Week 1-2)
- Boot from Live USB. Nothing touches your hard drive.
- Explore the desktop. Open every menu. Don't worry about breaking anything.
- Keep Windows running on the hard drive — it's your safety net.

### Stage 2: Dual Boot (When you're ready to commit)
- Keep Windows AND have Linux on the hard drive.
- At startup, choose: Windows or Linux.
- Use Windows for things you still need it for. Use Linux for everything else.
- Gradually spend more time in Linux.

### Stage 3: Full Linux (When Windows feels slow and unnecessary)
- Remove Windows, use the full disk for Linux.
- Your old laptop will feel brand new.
- All your tools (LibreOffice, Firefox, QGIS, Python) are free and pre-installed.

---

## What You GAIN by Switching

| Windows on old hardware | Linux on the same machine |
|-------------------------|--------------------------|
| Slow boot (2-5 minutes) | Fast boot (30-60 seconds) |
| System uses 2-3GB RAM at idle | System uses 200-500MB at idle |
| Fans spinning, laptop hot | Cooler, less CPU usage |
| Updates take hours, force restart | Updates are optional, restart when YOU want |
| Antivirus needed, slows system | Antivirus unnecessary (built-in security) |
| Software costs thousands | Everything is FREE |
| License expires, need to buy again | Never expires |
| Can't see or change the code | Open source — you can inspect and modify |
| Microsoft decides when to stop supporting | Community supports it forever |

---

## What You Can STILL DO

Students often worry they'll lose access to their work. You won't:

- **USB drives** — Plug in any USB, it works. Read and write NTFS, FAT32, exFAT.
- **Printers** — Most work out of the box (plug and play).
- **PDF files** — Open and create them with Document Viewer and LibreOffice.
- **Microsoft Office files** — Open and edit .docx, .xlsx, .pptx in LibreOffice. Save back to the same format.
- **Photos and images** — View, edit, organize them with GIMP and Ristretto.
- **Email** — Thunderbird connects to Gmail, Yahoo, Outlook.com, any email provider.
- **Web browsing** — Firefox (or Chrome) works identically to Windows.
- **WiFi and Bluetooth** — Supported on most hardware.
- **External monitors** — Plug in via HDMI or VGA, works immediately.
