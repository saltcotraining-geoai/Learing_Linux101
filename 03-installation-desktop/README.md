# Week 3 — Installing Linux and Your First Desktop Tour

**Note:** Some students may install Linux on their hard drive (dual boot with Windows). Others will continue using the Live USB with persistence. Both paths are valid. This lesson covers both scenarios.

---

## Part 1 — Live USB vs Full Installation

Let's clarify the options:

| Approach | What it means | Best for |
|----------|--------------|----------|
| **Live USB + persistence** | Linux runs from USB. Save file on USB keeps your work. Nothing on hard drive. | Trying Linux, students who share a computer, no risk |
| **Dual boot** | Both Windows and Linux on the hard drive. Choose at startup. | Students with their own laptop who want Linux permanently |
| **Full Linux** | Replace Windows entirely with Linux | Old laptops where Windows is slow anyway |

**For this course, either approach works.** All exercises work the same way on both.

---

## Part 2 — Installing AntiX to Hard Drive (Optional)

If you want Linux permanently on your laptop, you can install from the Live USB.

**WARNING:** This modifies your hard drive. Back up your files first if you have anything important.

**Step-by-step:**

1. Boot from the USB (same as last week)
2. On the desktop, find and click the **Install** icon (looks like a hard drive)
3. The installer will walk you through:
   - **Language** — choose English
   - **Time zone** — find your location
   - **Keyboard layout** — QWERTY (US) unless you use a different layout
   - **Partitioning** — THIS IS THE CRITICAL STEP
   - **User account** — create a username and password
   - **Install** — wait 10-15 minutes
4. When done, restart, remove the USB, and boot from the hard drive

**Partitioning explained simply:**

Think of partitioning like dividing a room into sections:

- **Erase entire disk** — removes everything, installs Linux only. Simplest but permanent.
- **Install alongside Windows** — shrinks Windows to make room for Linux. You choose which to boot at startup. **Recommended for beginners.**
- **Manual partitioning** — for advanced users. Skip this.

> **Pro tip for beginners:** Choose "Install alongside Windows" if Windows is already there. Choose "Erase entire disk" if it's an old laptop you're dedicating to Linux.

---

## Part 3 — First Boot: The Desktop Tour

Whether you booted from USB or installed, you'll see a desktop. Let's take a tour.

**For AntiX (our recommended distro), the desktop looks like this:**

```
┌──────────────────────────────────────────────────────────────┐
│ [Menu]  Firefox  Terminal  File Manager    ┌──────┐         │
│                                             │ 10:45│         │
│                                             └──────┘         │
│                                                              │
│     (Desktop area — right-click for menu)                    │
│                                                              │
│                                                              │
│                                                              │
│   [Workspace 1]  [Workspace 2]  [Workspace 3]  [Workspace 4] │
├──────────────────────────────────────────────────────────────┤
│  [Show Desktop]  [Running Apps]              [Volume] [WiFi]  │
└──────────────────────────────────────────────────────────────┘
```

**Key parts of the desktop:**

| Element | What it does |
|---------|-------------|
| **Menu button** | Opens the application menu (like Windows Start) |
| **Quick-launch icons** | Shortcuts to common apps (browser, terminal, file manager) |
| **Taskbar / Panel** | Bottom bar showing running apps and system info |
| **System tray** | Right side — clock, volume, WiFi, battery |
| **Workspace switcher** | Virtual desktops — spread your work across multiple screens |
| **Desktop area** | Right-click for options like "Create folder", "Change wallpaper" |

---

## Part 4 — The Application Menu

Click the **Menu** button (usually in the bottom-left corner).

You'll see categories:

| Category | What you'll find |
|----------|-----------------|
| **Accessories** | Calculator, text editor, file manager |
| **Internet** | Firefox browser, email client |
| **Office** | LibreOffice (Writer, Calc, Impress — like Word, Excel, PowerPoint) |
| **Graphics** | Image viewer, screenshot tool |
| **System** | Terminal, system settings, package manager |
| **Preferences** | Desktop settings, appearance |

> **Try:** Open Firefox/LibreOffice/Calculator. Click around. See how it feels compared to Windows.

---

## Part 5 — Personalizing the Desktop

Make Linux feel like yours:

**Change wallpaper:**
1. Right-click on the desktop
2. Choose "Desktop Settings" or "Change wallpaper"
3. Pick a background image

**Add app shortcuts:**
1. Find the app in the menu
2. Right-click → "Add to desktop" or "Add to panel"

**Change the panel position:**
1. Right-click on the panel (bottom bar)
2. Look for "Panel Preferences"
3. Move it to top, left, or right

**Workspaces (virtual desktops):**
- Click on "Workspace 2" in the panel
- It's like having multiple monitors — spread different tasks across workspaces
- Browser on workspace 1, terminal on workspace 2, file manager on workspace 3

---

## Part 6 — The File Manager

Open the file manager (icon looks like a folder or filing cabinet).

This is like Windows Explorer or macOS Finder.

```
File Edit View Go Bookmarks Help
┌──────────────────────────────────────────────────────────────┐
│  ◀  ▲  /home/student                                         │
├──────┬───────────────────────────────────────────────────────┤
│      │  Name           Size  Type        Modified             │
│  /   │  ────────      ─────  ────────    ──────────            │
│  home│  Desktop        ...    Directory   ...                  │
│  ... │  Documents      ...    Directory   ...                  │
│      │  Downloads      ...    Directory   ...                  │
│      │  Music          ...    Directory   ...                  │
│      │  Pictures       ...    Directory   ...                  │
│      │  linux101       ...    Directory   ...                  │
└──────┴───────────────────────────────────────────────────────┘
```

**Key differences from Windows:**
- No C: drive. Everything starts from `/` (root)
- Your home folder is `/home/student` (or `/home/yourname`)
- The sidebar shows shortcuts to common folders
- Right-click works the same way — create folder, rename, delete

---

## Part 7 — Connecting to WiFi (if available)

1. Click the network icon in the system tray (bottom-right)
2. Select your WiFi network
3. Enter the password
4. Done — Firefox should now work

If you're using a Live USB without persistence, you'll need to reconnect WiFi every time you boot. With persistence, it remembers.

---

## Part 8 — Shutting Down and Saving Work

**If using Live USB with persistence:**
- The system saves your files and settings to the USB when you shut down
- Shut down normally: Menu → Logout → Shutdown
- Wait for the screen to go black before removing the USB

**If installed on hard drive:**
- Just shut down normally: Menu → Logout → Shutdown
- Your work is saved on the hard drive

---

## Self-Test (Discussion)

1. What's the difference between a Live USB and a full installation?
2. When you boot from a Live USB, is anything written to your hard drive?
3. Where is your home folder located?
4. What are workspaces for?
5. How do you open the application menu in AntiX?
6. What should you always do before removing a Live USB?

---

## Homework

1. Boot Linux and explore the application menu. Open 3 applications you've never used before.
2. Customize your desktop — change the wallpaper and add a shortcut to the terminal.
3. Open the file manager. Navigate to:
   - `/` (root) — what's there?
   - `/home` — who else has a folder here?
   - `/etc` — what kind of files live here?
4. Practice switching between workspaces. Open Firefox in workspace 1, file manager in workspace 2, terminal in workspace 3.
5. **For the YouTube video viewers:** Pause the video and explore your desktop for 10 minutes before continuing to the next lesson.
