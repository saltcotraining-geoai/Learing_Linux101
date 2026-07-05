# Linux 101 — Open Source Course for Students with Limited Resources

A complete 12-week Linux course designed for students with **old laptops, limited electricity, variable internet, and no money for software**. Teaches Linux from the ground up, bridging into QGIS and Python for open-source GIS.

Created by Sallah Yahya — GIS Analyst/Open source trainer and educator.

---

## Who This Is For

| Group | Hardware | What they can learn |
|-------|----------|-------------------|
| 📱 **Group 1: Phone only** | Android phone + Termux | Terminal, Python, scripting — **70% of course** |
| 💻 **Group 2: Old PC (1-2GB RAM)** | Old laptop → install AntiX Linux | Terminal + desktop + Python — **85% of course** |
| 🖥️ **Group 3: Decent PC (4GB+ RAM)** | Dual boot Linux + Windows | **Full course** — Linux + QGIS + PyQGIS |

See `student-setup-guide.md` for details.

---

## Course Contents

```
01-why-linux/                    # Why Linux? Open source mission
02-choosing-distro/              # Choosing a distro + bootable USB + dual boot install
03-installation-desktop/         # Installation + desktop tour
04-desktop-file-manager/         # Daily desktop use (file manager, settings)
05-software-installation/        # Package manager (with/without internet)
06-terminal-basics/              # Terminal intro + peek at Python/QGIS
07-files-and-text/               # cp, mv, rm, nano, wildcards
08-searching-pipes/              # grep, wc, pipes, find
09-permissions-processes/        # chmod, sudo, ps, kill, background jobs
10-scripting/                    # Bash scripting (variables, loops, conditions)
11-gis-install-first-map/        # QGIS install + first map
12-python-pyqgis-bridge/         # Python basics + PyQGIS intro
```

### Supporting Files

| File | What it is |
|------|-----------|
| `student-setup-guide.md` | Which setup fits you (phone / old PC / decent PC) |
| `windows-to-linux-dictionary.md` | Map every Windows concept to Linux |
| `termux-offline-guide.md` | Learn Linux on an Android phone (offline) |
| `instructor-guide.md` | How to deliver this course in a classroom |
| `bootable-usb-guide.md` | Create bootable Linux USBs |
| `cheatsheet.md` | Quick command reference (printable) |
| `resources.md` | Offline practice ideas |
| `data/` | Sample GIS data for all exercises |
| `printables/` | One-page printable cards for each group |

---

## How to Use This Course

### As a Self-Learner
1. Read `student-setup-guide.md` — find your group
2. Follow the 12 weeks in order (01 through 12)
3. Each week has a `README.md` with lesson content and exercises
4. Use `data/` for hands-on practice
5. Print `cheatsheet.md` for quick reference

### As an Instructor
1. Read `instructor-guide.md` for delivery tips
2. Prepare USBs using `bootable-usb-guide.md`
3. Use the 12-week structure for your class schedule
4. Distribute `printables/` cards to match each student's hardware
5. All materials work offline — no internet required in class

### As a YouTube Creator
Each week folder contains a `recording-script-video*.md` for timed video production and a `video-*-slides.pptx` for accompanying presentations.

---

## Prerequisites

- **Laptop:** Any — even 10+ years old with 1-2GB RAM (or an Android phone)
- **Storage:** 4GB+ USB stick (for bootable Linux)
- **Internet:** Only needed once to download the Linux ISO (instructor can provide)
- **Cost:** Zero. All software is free and open source.

---

## License

This work is licensed under the **GNU General Public License v3.0**.

You are free to:
- **Use** this course for any purpose
- **Share** it with anyone
- **Modify** it for your own students
- **Distribute** your modified version

Under one condition: any modified version must also be open source under GPL v3.

See `LICENSE` for details.

---

## Credits

Created by Sallah Yahya — GIS Analyst/Open source trainer and educator.

YouTube channel: https://www.youtube.com/@saltcoTraining 
GitHub: https://github.com/saltcotraining-geoai  
Platform: Saltco Training

*This course is part of a mission to bridge the digital gap by sharing knowledge, teaching open source tools from the ground up, so anyone — regardless of their resources — can learn, create, and build a career with technology.*

---

## Support

- Found a bug or have a suggestion? Open an issue on GitHub.
- Want to contribute? Fork the repo and submit a pull request.
- Questions? Reach out via saltco.training@gmail.com

**If you use this course to teach a class, I'd love to hear about it. Open an issue and share your story.**
