# Week 2 — Choosing a Distribution and Creating a Bootable USB

**Goal:** By the end of this session, every student will have a bootable Linux USB in their hands.

---

## Part 1 — What Is a Distribution?

Linux is the engine. A **distribution** (distro) is the complete car — the engine plus the steering wheel, seats, radio, and paint job.

A distro = Linux kernel + desktop environment + pre-installed software + package manager

**Think of it like this:**

| Type | Kernel | Desktop look | Apps included | How to install more |
|------|--------|-------------|---------------|-------------------|
| Windows | Windows NT | One look (Windows) | Microsoft apps | Download .exe files |
| Ubuntu | Linux | GNOME (modern) | Firefox, LibreOffice | `apt install` |
| AntiX | Linux | IceWM (lightweight) | Browser, editor | `apt install` |
| Puppy Linux | Linux | JWM (ultra-light) | Minimal | Package manager |

**For this course, we'll recommend one of three, depending on your laptop:**

---

## Part 2 — Which Distro Is Right for You?

Here's the guide you'll use:

| Your laptop | RAM | Recommend | Why |
|------------|-----|-----------|-----|
| Very old (2007-2012) | 1-2 GB | **Puppy Linux** | Runs entirely in RAM. Extremely fast. ~300MB download. |
| Old (2010-2016) | 2-4 GB | **AntiX** | Full Debian Linux. Still fast. ~700MB download. Familiar interface. |
| Modern-ish (2015+) | 4+ GB | **Lubuntu** or **Xubuntu** | Looks like Windows. Full-featured. Easier transition. |

**My recommendation for this course: AntiX**

Why:
- Works on almost any laptop (256MB RAM minimum)
- Includes a terminal, file manager, browser
- Based on Debian (same as Ubuntu — lots of software available)
- Persistent save file means students keep their work
- Light enough that the laptop feels fast — important for beginners

---

## Part 3 — What Is a Bootable USB?

Normally, your computer starts Windows from the internal hard drive. A **bootable USB** is a USB stick that contains a whole operating system. When you start the computer, you can choose to boot from the USB instead of the hard drive.

**Two modes:**

| Mode | What happens | Changes saved? |
|------|-------------|----------------|
| **Live** (Try) | Linux runs from USB, doesn't touch hard drive | **No** — everything resets on reboot |
| **Live + Persistent** | Linux runs from USB, but saves settings/files to USB | **Yes** — student work stays |
| **Full Install** | Linux is installed on the hard drive (dual boot or replace) | **Yes** — permanent |

For this course, we'll start with **Live + Persistent** mode. Nothing touches the student's hard drive. If they remove the USB, the laptop boots normally into Windows.

---

## Part 4 — Step by Step: Creating the USB (For the Instructor)

*Students: your instructor will do this or guide you through it.*

**What you need:**
- A USB stick (4GB minimum, 8GB recommended)
- The Linux ISO file (the instructor has this)
- A computer with internet (just the instructor needs this)

**Step 1 — Download the ISO (Instructor only)**

```
AntiX:  https://antixlinux.com/download/
Puppy:  http://puppylinux.com/
Lubuntu: https://lubuntu.net/downloads/
```

**Step 2 — Write the ISO to USB**

**On Windows (using Rufus — portable, no install needed):**
1. Download Rufus from `https://rufus.ie/` (portable version)
2. Plug in USB stick
3. Open Rufus
4. Device: Select your USB stick
5. Boot selection: Click SELECT → choose the .iso file
6. Partition scheme: MBR (for most older laptops)
7. Click START → OK → wait 5-10 minutes

**On Linux:**
```bash
# Find your USB (usually /dev/sdb or /dev/sdc)
lsblk

# Write the ISO (replace /dev/sdX with your device)
sudo dd if=antix-22.iso of=/dev/sdX bs=4M status=progress
```

**Step 3 — Set up persistence (for AntiX)**

When you boot AntiX for the first time:
- At the boot menu, press **F2**
- Set **Persistent save** size: 1024 MB (1GB is plenty)
- This creates a save file on the USB — all student work will be saved here

---

## Part 5 — Booting From USB the First Time

Now the exciting part. Let's start Linux.

1. **Plug the USB** into the laptop
2. **Restart the computer**
3. **Press the boot menu key** immediately when the screen lights up:

| Brand | Key |
|-------|-----|
| Lenovo | F12 |
| Dell | F12 |
| HP | F9 |
| Acer | F12 |
| Asus | ESC |
| Samsung | F2 or F10 |
| Generic | Try F12, ESC, or F2 |

4. **Select the USB drive** from the list (use arrow keys + Enter)
5. **Choose "Try" or "Live"** (NOT "Install" — not yet!)
6. **Wait 30-60 seconds** — Linux is loading into RAM

If nothing happens:
- Restart again
- Enter BIOS setup (usually F2 or DEL)
- Find "Boot" tab
- Disable **Secure Boot**
- Set USB as first boot device
- Save and exit

---

## Part 6 — First Look: You're Running Linux!

Congratulations. You just booted a complete operating system from a USB stick. This works on ANY laptop, regardless of what's on the hard drive.

Look at the screen:
- You should see a desktop (looks different depending on the distro)
- There's probably a menu button in the corner
- There's a clock
- There's probably an icon for the file manager
- There's a terminal icon (look for "Terminal" or "LXTerminal")

**You don't have to install anything to use Linux. You're already using it.**

---

## Part 7 — Shutting Down Properly

Never just pull the USB out.

**To shut down:**
1. Click the menu → Logout → Shutdown
2. OR open a terminal and type: `sudo poweroff`
3. Wait for the screen to go completely black
4. Remove the USB

**To restart:**
1. Menu → Logout → Restart
2. OR terminal: `sudo reboot`

---

## Homework

1. **If you have your USB:** Boot Linux at home. Just explore for 10 minutes. Click around. Open the file manager. Look at the menu. Don't worry about breaking anything — it's all in RAM.
2. **If you don't have a USB yet:** Tell the instructor what kind of laptop you have (brand, how old, how much RAM) so they can prepare the right distro.
3. **Write down** one thing you noticed that was different from Windows. One thing that was similar.
4. **Try the boot menu** on your laptop at home. Find the key. Write it down. You'll need it every time.
