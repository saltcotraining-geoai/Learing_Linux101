# Recording Script — Video 4: Installing Linux Permanently (Dual Boot)

**Duration:** ~25 minutes  
**Style:** Live screen recording. Boot from USB, run the installer, show every click.  
**Goal:** Student installs Linux alongside Windows on their hard drive. They keep Windows as a safety net.

**WARNING:** Record this on a TEST machine, not your main computer. The installer modifies the hard drive.

---

## 0:00 — Intro: "Time to Commit" (2 min)

**[Camera, no screen share]"

"Welcome back to Linux 101.

So far, you've been running Linux from a USB stick. It works, but there are limits:
- You can't use the full hard drive space
- Booting from USB is slower than the internal drive
- You have to carry the USB everywhere

Today, we fix that. We're going to install Linux **permanently** on your laptop — alongside Windows.

This is called **dual booting**. Every time you start the computer, you choose: Windows or Linux.

**You will NOT lose Windows.** You will NOT lose your files. Windows stays exactly as it is — it just shares the hard drive with Linux.

By the end of this video, you'll have Linux installed permanently. No more USB needed."

---

## 2:00 — The Three Options: Live USB vs Dual Boot vs Full Linux (3 min)

**[Screen share — show a simple diagram slide]"

"Let me explain the three options clearly."

**[Show slide with three columns]"

**Option 1: Live USB (what you've been doing)**
- Linux runs from USB. Nothing on hard drive.
- ✅ Safe — nothing changes
- ❌ Slower, need USB every time, limited space

**Option 2: Dual Boot (what we're doing today)**
- Both Windows and Linux on the hard drive. Choose at startup.
- ✅ Keep Windows + get full-speed Linux
- ✅ Safety net — you can always go back
- ❌ Need to free up some hard drive space (20GB is enough)

**Option 3: Full Linux (only when you're ready)**
- Replace Windows entirely. Whole disk is Linux.
- ✅ Maximum space and speed
- ❌ Windows is gone. No going back easily.

"Today we do **Option 2: Dual Boot**. It's the safest path. You keep Windows for school or work, and Linux for everything else. Over time, you'll find yourself booting into Windows less and less."

---

## 5:00 — Before You Start: BACKUP (2 min)

**[Camera or screen share with checklist]"

"Before we touch anything inside the computer, I need you to do ONE thing:

**Back up your files.**

This is not because Linux will delete them — it won't. This is because hard drives fail. USB sticks get lost. Power goes out. Back up your important files to a USB drive or cloud.

What to back up:
- Documents (school papers, reports)
- Photos and videos
- Browser bookmarks (export them)
- Any project files

If you don't have anything you'd cry about losing, you're fine. If you do — back it up now."

**[Pause for effect]"

"Done? Let's continue."

---

## 7:00 — Step 1: Free Up Space on Windows (4 min)

**[Boot into Windows on the recording machine]"

"We need to shrink the Windows partition to make room for Linux. This is safe — Windows has a built-in tool for it."

**[Show each step on screen]"

**Step 1:** Right-click the Start button → **Disk Management**.

**[Wait for the window to open]"

**Step 2:** Look at your drives. You'll see partitions labeled C:, maybe D:.

**Step 3:** Right-click the C: partition → **Shrink Volume**.

**[Click through slowly]"

"A dialog appears asking how much to shrink. I'll enter **25600** (that's 25 Gigabytes).

20-30 GB is plenty for Linux. If you have space, go bigger — 50 GB is comfortable.

**[Click Shrink]"

"Wait a minute. Now you see **Unallocated Space** on the drive. That's the empty space we'll use for Linux."

**[Point to the unallocated space]"

"This is all we need to do in Windows. Close Disk Management, shut down Windows."

**[Show shutdown]"

"Now insert your Linux USB and restart."

---

## 11:00 — Step 2: Boot From USB and Start the Installer (3 min)

**[Boot from USB — same process as Video 2]"

"Plug in your Linux USB. Restart. Press your boot menu key. Select the USB."

**[Wait for Linux to load]"

"Once the desktop appears, find the **Install** icon. In AntiX, it looks like a hard drive with an arrow. In Ubuntu/Lubuntu, it says 'Install [Distro Name]' on the desktop."

**[Double-click the installer]"

"The installer opens. We'll walk through the screens together.

- **Language:** English
- **Location:** Your region (sets time zone)
- **Keyboard:** English (US) or your layout
- **Username:** Create a username and password. Write this down — you'll need it every time you log in."

**[Fill in each screen, speak slowly]"

---

## 14:00 — Step 3: The Critical Screen — Partitioning (5 min)

**[Zoom in on the partitioning screen]"

"This is the screen that scares most people. Don't panic."

**[Show the partitioning options]"

"The installer asks: **How do you want to partition?**"

"**Option A:** 'Install alongside Windows' — the installer will automatically shrink Windows and make room. This is what I recommend for beginners.

**Option B:** 'Erase entire disk' — deletes everything. Don't choose this.

**Option C:** 'Manual partitioning' — for advanced users. Skip this."

**[Select 'Install alongside Windows']"

"The installer shows you a visual slider. You can drag it to decide how much space each OS gets."

**[Drag the slider]"

"Windows gets most of the space. Linux gets whatever you freed up earlier. I'll set it to 25GB for Linux."

**[Click Continue]"

"The installer now shows what it's about to do:
- Shrink Windows partition
- Create a Linux partition in the empty space
- Install the bootloader (this lets you choose OS at startup)"

**[Click Install Now]"

"Confirm, enter your password, and the installation begins."

**[Show the progress bar]"

"The actual installation takes 10-15 minutes. This is a good time to stretch, get water, or watch the progress."

**[Speed up the video or wait briefly]"

---

## 19:00 — Step 4: First Boot After Installation (3 min)

**[Restart the computer]"

"The installation is complete. It says 'Please restart.' I'll restart now."

**[Computer restarts — show the new boot screen]"

"Look at this! When the computer starts, you now see a menu:

```
[AntiX Linux]
[Advanced options for AntiX]
[Windows]
```

**[Point to each option]"

"Here's what you do:
- **Arrow down** to select Windows, press Enter → you boot into Windows
- **Press Enter** on AntiX → you boot into Linux

After 10 seconds, it automatically boots into the first option (Linux)."

**[Select AntiX, let it boot]"

"And here we are — Linux installed on the hard drive. Notice how much faster it boots compared to the USB? That's because it's reading from the internal drive now."

---

## 22:00 — Step 5: Post-Installation Checklist (2 min)

**[On the freshly installed Linux desktop]"

"You have Linux installed. Now do these things:

**1. Connect to WiFi** — click the network icon, select your network, enter the password.

**2. Open a terminal and update:**

```bash
sudo apt update && sudo apt upgrade
```

(This updates everything to the latest version. If you have no internet, skip this step.)

**3. Check the sound** — click the speaker icon, make sure volume is up.

**4. Open the file manager** — your Windows files are accessible under **File System** → **media** or in the sidebar as a mounted drive.

**[Show Windows files being accessible from Linux]**

"See? All your Windows files are still there. Documents, photos, everything. Linux can read them perfectly. You didn't lose anything."

---

## 24:00 — Outro: "You're Now a Dual-Boot User" (1 min)

**[Camera]"

"Here's what just happened:

- You kept Windows exactly as it was
- You installed Linux alongside it
- You can choose which one to use every time you start the computer
- Your Windows files are accessible from Linux

This is the best of both worlds. Windows for what you need it for. Linux for everything else.

Over the next few weeks, boot into Linux more and more. Open the terminal. Practice your commands. You'll find yourself going back to Windows less and less.

**One thing to remember:** If you ever need to change the default OS or fix the boot menu, we'll cover that in a future video. For now, enjoy your new dual-boot setup.

In the next video, I'll show you how to set up your new Linux system — install essential software, connect everything, and make it feel like home.

See you in Video 5."

**[Fade out]**

---

## Production Notes

| Segment | Time | Screen | Critical Details |
|---------|------|--------|-----------------|
| Intro | 0-2 | Camera | Reassure: "You won't lose Windows" |
| Three options | 2-5 | Slide with 3 columns | Show Live USB vs Dual Boot vs Full Linux |
| Backup warning | 5-7 | Camera + checklist | Strong warning — don't skip this |
| Shrink Windows | 7-11 | **Live Windows** | Open Disk Management, shrink C: |
| Boot and install | 11-14 | Live USB boot | Walk through installer screens |
| Partitioning | 14-19 | **Installer partitioning screen** | Most important 5 minutes — speak slowly |
| First boot | 19-22 | Boot menu + Linux desktop | Show the dual boot menu |
| Post-install | 22-24 | Fresh Linux desktop | WiFi, update, Windows files accessible |
| Outro | 24-25 | Camera | Celebrate the milestone |

**WARNING:** Practice this on a test machine FIRST. You will be modifying partitions on camera. A mistake could delete data. Know exactly which options to click.

**Prep checklist:**
- [ ] Test machine with Windows installed + important test files
- [ ] Linux USB with the distro you're installing
- [ ] Know the exact menu path in the installer (varies by distro)
- [ ] Pre-shrink Windows partition to save time (or do it live — authentic but slower)
- [ ] Have backup media ready (USB with backup of test files)
- [ ] Know the boot menu key for the test machine
- [ ] After recording, verify dual boot works by restarting twice
- [ ] Practice the partitioning screen 3 times — this is where viewers get nervous
