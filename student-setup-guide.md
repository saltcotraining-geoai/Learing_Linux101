# Which Setup Is Right for You?

**Choose the group that matches what you have.**

---

## Group 1: Smartphone Only

**You have:** An Android phone (any model, any year)  
**You don't have:** A laptop or PC

### Your Setup

```
📱 Android phone
   ↓
   Termux (free, no root)
   ↓
   Learn: Terminal, Python, file management, scripting
```

**Install:** Download Termux APK from F-Droid (ask your instructor). Install from USB or SD card. One-time setup, works forever offline.

**What you CAN learn:**
- ✅ All terminal commands: pwd, ls, cd, cp, mv, rm, mkdir
- ✅ nano text editor — write notes, edit files
- ✅ grep, pipes, wc — search and count
- ✅ Python programming — install with `pkg install python`
- ✅ Bash scripting — variables, loops, conditions
- ✅ Git — `pkg install git`
- ✅ File management — organize files, permissions

**What you CANNOT do on this setup:**
- ❌ QGIS or any desktop GIS
- ❌ Full Linux desktop (GUI)
- ❌ Dual boot or system installation
- ❌ Process large datasets (satellite images)

**Best for:** Terminal practice, Python learning, building coding skills. You can do 70% of this course on your phone.

> **Power tip:** One full phone charge gives you 4+ hours of Termux practice. Use dark theme, dim screen, close other apps.

---

## Group 2: Old PC/Laptop (1-2GB RAM)

**You have:** An old laptop or PC with 1-2GB RAM  
**Hard drive:** Any size (40GB+ is fine)  
**Current OS:** Windows that barely runs, or no OS at all

### Your Setup

```
💻 Old laptop (1-2GB RAM)
   ↓
   Lightweight Linux (AntiX or Puppy Linux)
   ↓
   Install: Bootable USB or hard drive (replace Windows)
   ↓
   Learn: Terminal + lightweight desktop + Python + basic tools
```

**Recommended distro:**
- **AntiX** — if 1-2GB RAM (full Debian, runs great)
- **Puppy Linux** — if only 1GB (runs entirely in RAM)

**Should you dual boot?** Probably not. With 1-2GB RAM and a small hard drive, Windows takes resources you don't have. Install Linux directly. Your old laptop will feel brand new.

**What you CAN learn:**
- ✅ Full terminal + Python + scripting
- ✅ Lightweight desktop (file manager, browser, text editor)
- ✅ Install software via apt (if internet available)
- ✅ LibreOffice (basic documents)
- ✅ Firefox browsing (lighter than Chrome)

**What you CANNOT do on this setup:**
- ❌ QGIS (too heavy)
- ❌ Heavy web browsing (many tabs)
- ❌ Video editing or large image processing
- ❌ Run Windows programs

**Best for:** Full Linux experience on a budget. This is the most common setup for students with limited resources. You can learn EVERYTHING except GIS.

> **Power tip:** Use the terminal as much as possible. The terminal uses almost no resources compared to a graphical app. Your 2GB laptop will feel snappy if you stay in the terminal.

---

## Group 3: Decent PC/Laptop (4GB+ RAM)

**You have:** A laptop or PC with 4GB+ RAM  
**Storage:** 100GB+ free space  
**Current OS:** Windows still works, but you want Linux

### Your Setup

```
💻 Decent laptop (4GB+ RAM)
   ↓
   Dual boot: Windows + Linux (Lubuntu / Xubuntu / Ubuntu)
   ↓
   Learn: Terminal + desktop + QGIS + Python + PyQGIS
```

**Recommended distro:**
- **Lubuntu** (4GB RAM) — lightweight, familiar desktop
- **Xubuntu** (4GB RAM) — similar, slightly heavier
- **Ubuntu** (8GB+ RAM) — full experience

**Dual boot:** Yes — keep Windows for what you need, use Linux for everything else.

**What you CAN learn:**
- ✅ EVERYTHING in this course
- ✅ Full terminal + Python + scripting
- ✅ QGIS — load data, make maps, export
- ✅ PyQGIS — automate GIS with Python
- ✅ LibreOffice, Firefox, multimedia
- ✅ All desktop apps

**What you CANNOT do on this setup:**
- ❌ Very heavy 3D rendering (not the goal anyway)
- ❌ Video editing at 4K resolution

**Best for:** Full open-source experience. This group gets the complete course: Linux + QGIS + Python + career-ready skills.

---

## Side-by-Side Comparison

| What you can do | Phone-only | Old PC (2GB) | Decent PC (4GB+) |
|----------------|-----------|-------------|-----------------|
| Terminal (pwd, ls, cd) | ✅ | ✅ | ✅ |
| File management (cp, mv, rm) | ✅ | ✅ | ✅ |
| Text editing (nano) | ✅ | ✅ | ✅ |
| Searching (grep, pipes) | ✅ | ✅ | ✅ |
| Python scripts | ✅ | ✅ | ✅ |
| Bash scripting | ✅ | ✅ | ✅ |
| Desktop environment | ❌ | ✅ Lite | ✅ Full |
| Web browsing | ❌ (use phone browser) | ✅ | ✅ |
| LibreOffice | ❌ | ✅ | ✅ |
| QGIS | ❌ | ❌ | ✅ |
| PyQGIS | ❌ | ❌ | ✅ |
| Dual boot | ❌ | ❌ (install directly) | ✅ |
| Battery life per session | 4+ hours | 1-2 hours | 1-3 hours |
| Needs electricity? | Yes (but less) | Yes | Yes |

---

## Which Path Through This Course?

| Week | Phone-only | Old PC (2GB) | Decent PC (4GB+) |
|------|-----------|-------------|-----------------|
| 1-2 | Watch videos on phone | Watch + boot USB | Watch + boot USB |
| 3 | Skip (no desktop) | Practice desktop | Practice desktop |
| 4 | Install Linux on PC | **Install AntiX** (full) | **Dual boot** |
| 5-9 | All terminal lessons ✅ | All terminal + desktop ✅ | All terminal + desktop ✅ |
| 10 | Scripting ✅ | Scripting ✅ | Scripting ✅ |
| 11 | ❌ (no QGIS) | ❌ (no QGIS) | **QGIS** ✅ |
| 12 | ❌ (no PyQGIS) | ❌ (no PyQGIS) | **PyQGIS** ✅ |
| **Complete?** | **70% of course** | **85% of course** | **100% of course** |

Even phone-only students get 70% of the course. That's terminal skills + Python + scripting — which are the most valuable career skills anyway.
