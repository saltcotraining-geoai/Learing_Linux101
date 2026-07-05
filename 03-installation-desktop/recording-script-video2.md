# Recording Script — Video 2: Your First Look at Linux (Desktop + File Manager + Terminal)

**Duration:** ~25 minutes  
**Style:** Live screen recording. Boot Linux, walk through the desktop, then introduce the terminal.  
**Tool:** Kazam  
**Distro used in video:** AntiX (recommended for beginners)

---

## 0:00 — Intro / Recap (1.5 min)

**[Camera, no screen share]**

"Hello everyone, welcome back to Linux 101.

In Video 1, we talked about *why* Linux — the open source mission, the economic argument, and how this leads to QGIS, Python, and your career.

Today, we actually **use** Linux.

By the end of this video, you will:
- Boot Linux from your USB
- Navigate the desktop and file manager
- Create, copy, move, and delete folders
- Open the terminal for the first time — without fear

Let's start. Grab your USB and boot along with me."

---

## 1:30 — Booting Linux (Live Demo — 3 min)

**[Screen share — boot the computer live]**

"I'm going to restart my computer now. Watch the screen."

**[Boot the machine, press boot menu key, select USB]**

"Here I'm pressing F12 to get the boot menu. I select my USB drive. I choose 'Live' mode — not Install."

**[Linux loads — show the desktop appearing]**

"And here we are. This is **AntiX Linux** running on a [year] laptop with [RAM]. Notice how fast it boots — under a minute.

Nothing is installed on this laptop's hard drive. Everything runs from the USB. When I remove this USB and restart, the laptop goes back to exactly how it was before."

---

## 4:30 — Desktop Tour (5 min)

**[Screen share — AntiX desktop visible]**

"Let's take a tour. Look at your screen and find these parts:"

### The Desktop Layout

**[Use cursor to point as you talk]**

"At the bottom, we have the **panel** — this is your taskbar."

```
┌──────────────────────────────────────────────────────────────┐
│ [Menu]  Firefox  Terminal  File Manager        Clock  WiFi   │
│                                         [Workspace 1][2][3]  │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│                                                              │
│     (Desktop area — icons, wallpaper)                        │
│                                                              │
├──────────────────────────────────────────────────────────────┤
│  [Application icons]                        [System tray]     │
└──────────────────────────────────────────────────────────────┘
```

**[Click each as you name it]**

1. **Menu button** — bottom left. This is like the Windows Start button. Click it to see all your applications.
2. **Quick-launch icons** — Firefox browser, Terminal, File Manager. One click to open.
3. **Workspace switcher** — see those numbered boxes? That's one of Linux's superpowers. We'll use it in a moment.
4. **System tray** — clock, volume, WiFi, battery status.
5. **Desktop** — right-click for options.

"Let me open the menu and show you what's inside."

**[Open menu, browse categories]**

"Applications are organized by category:
- **Accessories** — Calculator, text editor
- **Internet** — Firefox browser
- **Office** — LibreOffice (documents, spreadsheets, presentations)
- **System** — Terminal, settings, package manager"

### Workspaces Demo

**[Click Workspace 2]**

"Watch this. I click 'Workspace 2' — the screen goes empty. I open Firefox here.

**[Open Firefox in workspace 2]**

Now I click back to Workspace 1 — Firefox is still there in workspace 2, but workspace 1 is clean.

**[Switch back and forth]**

This is like having multiple monitors without the hardware. Browser on workspace 1, file manager on workspace 2, terminal on workspace 3. Nothing overlaps."

> **For viewers:** "Pause the video and try switching workspaces. Click Workspace 2, then Workspace 3, then back to 1. See how they work?"

---

## 9:30 — File Manager (7 min)

**[Open the file manager — full screen it]**

"Now let's look at the **file manager**. This is where you'll spend most of your time — organizing files and folders.

Click the file manager icon, or Menu → Accessories → File Manager."

### The Layout

**[Point to each section]**

```
┌──────────────────────────────────────────────────────────────┐
│  File  Edit  View  Go  Bookmarks  Tools  Help                │
├────────┬─────────────────────────────────────────────────────┤
│ Places │  Name          Size  Type         Modified           │
│ ───────│  ────────      ────  ────────     ──────────          │
│  Home  │  Desktop       ...   Directory    ...                 │
│  File  │  Documents     ...   Directory    ...                 │
│  System│  Downloads     ...   Directory    ...                 │
│  ...   │                                                     │
└────────┴──────────────────────────────────────────────────────┘
```

"On the left is the **sidebar** — shortcuts to common folders. On the right is the **main area** — the contents of the current folder.

Your **home folder** is `/home/student` — this is YOUR space. Everything you create goes here."

### Creating Folders

**[Demo each action slowly]**

"Let's create some folders — this is how you'll organize your GIS projects later."

"**Create a folder:** Right-click in empty space → 'Create New' → 'Folder'. Name it `linux-course`."

**[Do it]**

"**Create another inside it:** Double-click `linux-course` to enter it. Right-click → Create New → Folder. Name it `week2`."

**[Do it]**

"**Create nested folders in one go:** I'll go back to my home folder. Right-click → Create New → Folder. I'm going to create a GIS-like structure — watch:"

**[Create: `projects/gis/data` — shows you can do it step by step]**

"But wait — there's a faster way. Let me show you the structure I want:"

```
linux-course/
├── projects/
│   └── gis/
│       ├── shapefiles/
│       ├── rasters/
│       └── csv/
├── notes/
└── scripts/
```

**[Create each folder by right-clicking in the file manager]**

"Right-click → Create New → Folder. Name it. Right-click again. Do this a few times, and you've got your project structure."

### Essential File Manager Actions

**[Demo each with cursor]**

| Action | How | Keyboard |
|--------|-----|----------|
| **Rename** | Right-click → Rename | F2 |
| **Copy** | Right-click → Copy | Ctrl+C |
| **Paste** | Right-click → Paste | Ctrl+V |
| **Delete** | Right-click → Move to Trash | Delete key |
| **Permanent delete** | Right-click → Delete | Shift+Delete |
| **Properties** | Right-click → Properties | — |

**[Show each one]**

"Let me copy a file. I'll right-click, choose Copy, navigate to another folder, right-click, Paste. Same as Windows."

**[Show Properties dialog]**

"Right-click → Properties shows you the file's size, location, and permissions. We'll learn about permissions in a later video."

### Real Exercise

**[Do this live]**

"Let me show you the folder structure you should create after this video:"

```
school/
├── notes/
├── assignments/
├── projects/
│   └── linux-course/
└── downloads/
```

**[Create it in the file manager]**

"Pause the video and create this same structure on YOUR computer. Go ahead — I'll wait."

**[Pause for effect, or say "Done? Let's continue."]**

---

## 16:30 — First Look at the Terminal (5 min)

**[Open the terminal — show the icon first]**

"Now for the part that scares most people — the terminal.

But here's the secret: the terminal is just **another way to do what you just did in the file manager**. Instead of clicking, you type.

Let me show you."

**[Open terminal: click the icon or Menu → System → Terminal]**

"Look at your screen. You'll see something like:"

```
student@antix:~$
```

"Let me decode this:"

```
student  @  antix  :  ~  $
   │         │        │  │
   │         │        │  └── "$" = normal user ("#" = admin)
   │         │        └───── "~" = my home folder
   │         └────────────── Computer name
   └──────────────────────── Your username
```

### Side-by-Side: File Manager vs Terminal

**[Split screen: file manager on left, terminal on right]**

"Let me show you how they connect."

"**In the file manager:** I'm in `/home/student`. Let me check:"

**[Point to the file manager location bar]**

"**In the terminal:** I type:"

```bash
pwd
```

"It says `/home/student`. Same place."

**[Run each command and point to the equivalent in the file manager]**

"**In the file manager:** I see folders — Desktop, Documents, Downloads..."

```bash
ls
```

"Same list."

"**In the file manager:** I double-click a folder to enter it."

```bash
cd Documents
pwd
ls
```

"I'm now inside Documents. Same result."

"**In the file manager:** I click the 'up' button."

```bash
cd ..
pwd
```

"I'm back."

### The Bridge

**[Switch between terminal and file manager]**

"Here's the key insight:

| In the file manager | In the terminal |
|--------------------|----------------|
| Double-click a folder | `cd folder-name` |
| See what's inside | `ls` |
| See where you are | Look at the address bar | `pwd` |

The terminal is NOT a different world. It's the same files, same folders — just faster.

Watch this:"

```bash
mkdir terminal-test
```

**[Switch to file manager, refresh]**

"See? The folder appeared in the file manager. Same system. Same files. Two ways to interact."

> **For viewers:** "Open your terminal and the file manager side by side. Type `pwd` in the terminal — where does the file manager say you are? They should match."

---

## 21:30 — Why Both Matter (2 min)

**[Camera, or screen share with terminal still open]]

"So why learn the terminal when the file manager works fine?

**The file manager** is great for:
- Browsing and exploring
- Looking at photos
- Simple copy/paste of a few files

**The terminal** is better for:
- Working with hundreds of files at once
- Automating repetitive tasks
- Running scripts and programs
- Working on remote servers
- Doing exactly what we'll do in later videos — GIS processing, Python scripts

Think of it this way:
- File manager = walking through a city
- Terminal = having a helicopter

Both get you there. But the helicopter is faster when it matters."

---

## 23:30 — Outro (1.5 min)

**[Camera]**

"Here's what to practice before Video 3:

1. **Boot Linux** from your USB at least 3 times — make the boot menu key automatic
2. **Explore the desktop** — open every menu category. Know where things are.
3. **Create the folder structure** I showed you — `school/projects/linux-course`
4. **Open the terminal** every time you use Linux — just type `pwd` and `ls`. Get comfortable with the black screen.
5. **Side by side** — have the file manager and terminal open at the same time. See how they show the same things.

In Video 3, we'll install software, learn more about the terminal, and start working with real files.

You've made it through the hardest part — the first time using Linux. Everything from here is easier because you already know how to navigate.

See you in Video 3."

**[Fade out]**

---

## Production Notes

| Segment | Time | Screen | Action |
|---------|------|--------|--------|
| Intro + recap | 0:00-1:30 | Camera | Warm greeting |
| Boot Linux | 1:30-4:30 | **Live boot** from USB | Restart computer on camera |
| Desktop tour | 4:30-9:30 | Live desktop | Point, click, switch workspaces |
| File manager | 9:30-16:30 | Live file manager | Create folders, copy, rename |
| Terminal intro | 16:30-21:30 | **Split screen**: file manager + terminal | Run pwd/ls/cd, connect both |
| Why both | 21:30-23:30 | Camera or terminal | Explanation |
| Outro | 23:30-25:00 | Camera | Recap + what's next |

**Prep checklist:**
- [ ] USB with AntiX ready to boot
- [ ] Know your boot menu key (F12, ESC, etc.)
- [ ] Have a second window layout ready — file manager on left, terminal on right
- [ ] Practice the boot sequence — it's live, no cuts
- [ ] Make sure the font in your terminal is large enough for viewers
- [ ] Create the demo folders beforehand so you don't fumble
