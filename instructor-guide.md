# Instructor Guide — Linux 101 (12-Week Version)

## Course Philosophy

This course is designed for students with **very limited resources** (old laptops, 4GB RAM, no internet, no money for software). 

Three principles:

1. **Motivation first** — Students need to know *why* Linux before learning *how*
2. **Desktop first, terminal later** — Use the GUI for weeks 1-5, introduce terminal only after students are comfortable
3. **Bridge to GIS** — Not all students come from geospatial backgrounds. GIS is the *destination*, not the starting point

---

## Course Structure

```
Phase 1: WHY + SETUP (Weeks 1-3)     ← New / No terminal
├── 01: Why Linux? Open source mission
├── 02: Choosing a distro + bootable USB
└── 03: Installation + desktop tour

Phase 2: DAILY LINUX (Weeks 4-5)      ← New / GUI only
├── 04: Desktop, file manager, settings
└── 05: Software installation (with/without internet)

Phase 3: TERMINAL BASICS (Weeks 6-8)  ← Adapted from old weeks 1-3
├── 06: Terminal intro (pwd, ls, cd, mkdir)
├── 07: Files & text (cp, mv, rm, nano)
└── 08: Searching & pipes (grep, wc, pipes)

Phase 4: POWER USER (Weeks 9-10)      ← Adapted from old weeks 4-6
├── 09: Permissions, sudo, processes
└── 10: Scripting

Phase 5: BRIDGE TO GIS (Weeks 11-12)  ← New
├── 11: Install QGIS, first map
└── 12: Python + PyQGIS on Linux
```

---

## YouTube Recording Strategy

| Type | Approach |
|------|----------|
| **Week 1** | Lecture-style with slides. No computer needed. |
| **Weeks 2-3** | Screen recording: show ISO download, Rufus, booting |
| **Weeks 4-5** | Screen recording: desktop tour, installing software |
| **Weeks 6-10** | Split screen: terminal on top, file manager below |
| **Weeks 11-12** | QGIS window + terminal side by side |

Each video should be 15-25 minutes. Short enough to rewatch. Long enough to cover one topic.

---

## Offline Classroom Setup (No Internet)

1. **Instructor USB** — Contains: Linux ISOs, all course materials, QGIS AppImage, cached .deb packages
2. **Student USBs** — Bootable Linux (AntiX or Puppy) with persistence
3. **Local package cache** — Copy `/var/cache/apt/archives/*.deb` from a machine with internet to a USB
4. **Copy course materials** — Copy `Learning_Linux101/` folder to each student USB after booting

---

## Week-by-Week Delivery Notes

### Week 1 — Why Linux?
- **No terminal.** No computer needed.
- Use a whiteboard. Draw the OS stack diagram.
- Tell stories of students who used open source to build careers.
- Discuss: "Who here has paid for software? How much?"
- Homework is reflection, not technical.

### Week 2 — Choosing Distro + Bootable USB
- Demo on projector: download ISO, run Rufus, boot from USB
- Let each student try booting their own USB
- Common problems: Secure Boot, boot menu keys — print a reference sheet

### Week 3 — Installation + Desktop Tour
- Walk through the desktop slowly. Point to each element.
- Have them open EVERY app in the menu at least once
- Practice: shutdown, remove USB, reboot

### Week 4 — Desktop & File Manager
- Emphasize: "Everything you do here, you'll later do faster in the terminal"
- File manager actions: copy, move, rename, delete folders
- Teach workspaces early — students love them

### Week 5 — Software Installation
- If internet available: `sudo apt install sl` and run `sl`
- If offline: demonstrate dpkg from USB
- Show Synaptic for GUI users

### Week 6 — Terminal Basics
- **Most important week.** Students are often intimidated.
- Keep it simple: pwd, ls, cd, mkdir
- Connect every command to a file manager action: "cd is like double-clicking a folder"
- The "aha moment" is when they navigate to `/var/log` and back in 2 seconds

### Week 7 — Files and Text
- Stress: `rm` is permanent. Say it 5 times.
- Demo `>` vs `>>` with clear examples
- Nano: let them struggle. Learning to exit nano is a rite of passage.

### Week 8 — Searching and Pipes
- This is the "superpower" week. Students realize the terminal beats clicking.
- Draw pipe diagrams on the board: `[cat] \| [grep] \| [wc]`
- Give them real tasks: "Find how many users are on this system"

### Week 9 — Permissions and Processes
- Demo: `chmod 000 file` then `cat file` fails — students gasp
- Two-terminal demo for kill: run sleep in one, kill from the other
- "This is how you'd stop a frozen QGIS processing job"

### Week 10 — Scripting
- Scripts are just lists of commands they already know
- Start with hello-world, add variables, add if/else, add loops
- The backup script example is their final exam

### Week 11 — QGIS
- Install QGIS first (from USB if offline)
- Load stations.csv — "This is the file we've been grepping all course"
- Style the map. Add base map. Export PNG.
- "You just did in QGIS what we did with grep, but now you can SEE it"

### Week 12 — Python + PyQGIS
- Python is just "scripting with better syntax"
- Read stations.csv in Python = same as `cat stations.csv`
- Show the translation table between Linux and Python
- End with: "You now have the foundation for anything — GIS, data science, web development"

---

## Assessment

| Week | Check |
|------|-------|
| 1 | Class discussion participation |
| 2 | Each student has a bootable USB |
| 3 | Can navigate the desktop and shut down properly |
| 4 | Can create folders and organize files in the file manager |
| 5 | Can install a package |
| 6 | Can navigate the filesystem with pwd/ls/cd |
| 7 | Can copy, move, delete, and nano-edit a file |
| 8 | Can use grep and pipes to search and count |
| 9 | Can change permissions and kill a process |
| 10 | Can write a simple 10-line script |
| 11 | Has made and exported a map in QGIS |
| 12 | Has run a Python script that reads a CSV |

---

## Equipment Checklist

- [ ] USBs (one per student, 4GB+)
- [ ] Linux ISOs downloaded (AntiX recommended)
- [ ] Course materials copied to each USB
- [ ] QGIS AppImage or .deb package on USB
- [ ] Boot menu key reference (printed)
- [ ] Cheatsheet (printed, one per student)
- [ ] Whiteboard markers
- [ ] Extension cord / power strip
- [ ] Spare laptop (in case a student's fails)

---

## Common Problems

| Problem | Solution |
|---------|----------|
| USB won't boot | Try different port. Disable Secure Boot. Check boot order. |
| Student lost in terminal | Have them type `pwd` first to reorient |
| Forgets `sudo` | Error message says "Permission denied" — that's the clue |
| "rm is scary" | Good. It should be. Teach respect, not fear. |
| QGIS too slow on old laptop | Use AntiX + QGIS AppImage. Close all other apps. |
| No internet at all | Pre-cache everything on instructor USB. Use local APT repo. |
