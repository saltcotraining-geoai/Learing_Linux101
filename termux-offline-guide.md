# Learning Linux on Android: Termux Offline Guide

**For students with limited electricity and internet.**

## Why Termux?

- Runs on ANY Android phone (even 5+ years old, 1GB RAM)
- Uses very little battery — 4 hours of practice on a single charge
- No root required
- All terminal commands work the same as on a Linux laptop
- Can be installed and run completely offline

## Step 1: Get the Termux APK (When you have internet)

1. On a phone/computer WITH internet, go to: **https://f-droid.org/packages/com.termux/**
2. Download the latest Termux APK file (~80 MB)
3. Copy the APK to a USB stick or SD card

**Alternative:** Your instructor can bring the APK on a USB stick to class.

## Step 2: Install Termux (No internet needed)

1. On your Android phone, open the file manager
2. Find the Termux APK file (on USB, SD card, or Downloads)
3. Tap it → "Install" → "Install anyway" (if security warning appears)
4. Wait 10 seconds — done

## Step 3: First Launch

1. Open **Termux** from your app drawer
2. Wait 5-10 seconds for the initial setup
3. You'll see:

```
$ 
```

That's the **prompt** — same as on a Linux laptop. You're ready.

## Step 4: Install Essential Packages (One-time, needs internet)

When you DO have internet, run this ONCE:

```
pkg update
pkg install python nano git
```

After this, everything works offline.

If you never have internet, Termux still works with built-in commands:
- `pwd`, `ls`, `cd`, `mkdir`, `cp`, `mv`, `rm`, `cat`, `echo`
- `less`, `head`, `tail`, `wc`
- `grep` (basic version works)
- These need no installation

## Step 5: Copy Course Files to Your Phone (Offline)

1. Your instructor provides the course files on a USB
2. Use an **OTG cable** (cheap, ~$2) to connect USB to phone
3. Or use a file-sharing app (if Bluetooth works)
4. Copy the `data/` folder to phone storage
5. In Termux: `cd /sdcard/data`

## What You Can Learn on a Phone

| Lesson | On Phone? | Same as Laptop? |
|--------|-----------|-----------------|
| pwd, ls, cd | ✅ Full | ⚠️ May need `termux-setup-storage` first |
| mkdir, touch | ✅ Full | ✅ Identical |
| cp, mv, rm | ✅ Full | ✅ Identical |
| nano (text editor) | ✅ Full | ✅ Identical |
| cat, less, head, tail | ✅ Full | ✅ Identical |
| grep, pipes, wc | ✅ Full | ✅ Identical |
| chmod, permissions | ✅ Partial | Some differences on Android |
| Python scripts | ✅ Full | ✅ Install via `pkg install python` |
| apt/packages | ✅ | Use `pkg` instead of `apt` |
| ps, top, kill | ✅ Full | ✅ Identical |
| bash scripting | ✅ Full | ✅ Identical |

## Power-Saving Tips

| Tip | Saves |
|-----|-------|
| Reduce screen brightness to 30% | ~30% more battery |
| Use dark theme (Termux has one) | ~15% more battery (AMOLED screens) |
| Close other apps when practicing | ~20% more battery |
| Download everything when internet IS available | No streaming = less data + less power |
| Charge phone to 100% before a practice session | Full 3-4 hours of use |

## Sample Practice Session (1 Hour, No Internet, No Laptop)

```
0-5 min:   Open Termux, type pwd, ls (warm up)
5-15 min:  Practice cd and navigating folders
15-30 min: Create files with touch, practice cp/mv/rm
30-45 min: Practice cat, grep, and pipes
45-55 min: Open nano, write 3 lines, save, exit
55-60 min: Review what you learned (mental or paper notes)
```

This session uses almost no battery. You can do it during daylight when power is out, then charge your phone when electricity returns.

## What You CANNOT Do on a Phone

- ❌ QGIS (desktop app)
- ❌ Full desktop GUI
- ❌ Dual boot installation
- ❌ Heavy file processing (large satellite images)

But everything else — terminal, Python, file management, scripting — works perfectly.

## Summary

| Device | Power for 4-hour session | What you can learn |
|--------|-------------------------|-------------------|
| Laptop | Full battery charge | Everything: terminal + QGIS + desktop |
| Phone + Termux | ~30% battery | Terminal, Python, files, scripting |
| Paper cheatsheet | Zero power | Review commands, plan practice |

**Best strategy:** Use the laptop when electricity is available. Use the phone anytime you have a few minutes. Use paper when there's no power at all.
