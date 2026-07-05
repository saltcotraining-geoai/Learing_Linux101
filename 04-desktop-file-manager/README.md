# Week 4 — Daily Desktop Use: File Manager, Settings, and Productivity

**Goal:** By the end of this session, you should feel comfortable using Linux as your everyday desktop. We focus on the graphical tools — the terminal comes next week.

---

## Part 1 — The File Manager In Depth

Open the file manager. This is where you'll spend most of your time.

### The Layout

```
┌──────────────────────────────────────────────────────────────┐
│  File  Edit  View  Go  Bookmarks  Tools  Help                │
├────────┬─────────────────────────────────────────────────────┤
│ Places │  Name          Size  Type         Modified           │
│ ───────│  ────────      ────  ────────     ──────────          │
│  🏠    │  Desktop       ...   Directory    ...                 │
│  student│ Documents     ...   Directory    ...                 │
│  💿    │  Downloads     ...   Directory    ...                 │
│  Desktop│ Music         ...   Directory    ...                 │
│  Documents│ Pictures    ...   Directory    ...                 │
│  Downloads│ Videos      ...   Directory    ...                 │
│  ...   │                                                       │
│  💻    │                                                       │
│  File System (/)│                                              │
└────────┴──────────────────────────────────────────────────────┘
```

**The sidebar (Places):**
- Your home folder (house icon)
- Removable drives (USB, external drives)
- Network locations
- Trash

**The main area:**
- Files and folders
- You can sort by name, size, type, or date
- Right-click for options: copy, paste, rename, delete, create new folder

### Essential File Manager Actions

| Action | How |
|--------|-----|
| **Create folder** | Right-click in empty space → "Create New" → "Folder" |
| **Create empty file** | Right-click → "Create New" → "Empty File" |
| **Rename** | Right-click → "Rename" (or F2) |
| **Copy** | Right-click → "Copy" (or Ctrl+C) |
| **Paste** | Right-click → "Paste" (or Ctrl+V) |
| **Delete** | Right-click → "Move to Trash" (or Delete key) |
| **Permanently delete** | Shift+Delete |
| **Properties** | Right-click → "Properties" (size, permissions, location) |
| **Open in terminal** | Right-click → "Open Terminal Here" |

> **Try:** In your home folder, create a new folder called `practice`. Inside it, create folders `documents`, `images`, and `projects`. Right-click each and check Properties.

### View Modes

| Mode | Best for |
|------|----------|
| **Icon View** | Visual browsing (photos, folders) |
| **List View** | Seeing details (size, date, type) |
| **Compact View** | Showing many files at once |

Toggle with the View menu or toolbar buttons.

### Showing Hidden Files

Files that start with a dot (`.`) are hidden. These are usually configuration files.

Press **Ctrl+H** to toggle hidden files on and off.

---

## Part 2 — System Settings

Open the system settings (Menu → Preferences → Settings or Control Center).

### Common Settings You'll Use

| Setting | Where to find it |
|---------|-----------------|
| **Change wallpaper** | Desktop Settings or Appearance |
| **Screen brightness** | Power Management or Display |
| **Sound volume** | Sound Settings (or click speaker icon) |
| **WiFi** | Network Connections |
| **Date and time** | Time Settings |
| **Language** | Language Support |
| **Screen resolution** | Display Settings |
| **Power saving** | Power Manager (when to sleep, dim screen) |

### Setting Up Your Printer (if available)

Most printers work automatically when plugged in. If not:
1. Menu → Settings → Printers
2. Click "Add"
3. It should detect your printer automatically

---

## Part 3 — Default Applications

Linux comes with installed applications for everyday tasks:

| Task | Application | Windows equivalent |
|------|------------|-------------------|
| Browse the web | Firefox | Chrome / Edge |
| Write documents | LibreOffice Writer | Microsoft Word |
| Spreadsheets | LibreOffice Calc | Microsoft Excel |
| Presentations | LibreOffice Impress | Microsoft PowerPoint |
| View images | Ristretto / GIMP | Photos / Photoshop |
| Play music | Audacious / VLC | Windows Media Player |
| Play videos | VLC / Gnome MPV | VLC |
| Text editor | Mousepad / Geany | Notepad / Notepad++ |
| PDF viewer | Document Viewer | Adobe Reader |
| Take screenshots | Screenshot tool | Snipping Tool |

> **Try:** Open LibreOffice Writer and type a few sentences. Save the file as `my-first-document.odt` in your `practice/documents` folder. This is the open-source equivalent of a Word document.

---

## Part 4 — Working With Files: Common Tasks

### Copying Files From a USB Drive

1. Plug in the USB
2. It appears on the desktop or in the file manager sidebar
3. Open it — browse the files
4. Copy (Ctrl+C) files you want
5. Navigate to your home folder or `Documents`
6. Paste (Ctrl+V)

### Ejecting a USB Safely

1. Right-click the USB drive in the file manager
2. Click "Eject" or "Safely Remove"
3. Wait for the notification that it's safe to remove
4. Pull out the USB

### Working With Archives (ZIP/RAR)

- **Extract:** Right-click the zip file → "Extract Here"
- **Create:** Right-click folder → "Compress" → choose ZIP or tar.gz

### Finding Files

| Method | How |
|--------|-----|
| **Browse** | Navigate folders manually |
| **Search** | Ctrl+F in the file manager, type the filename |
| **Recursive search** | In the file manager, use "Search" from the menu and choose "Search in subfolders" |

---

## Part 5 — Multiple Workspaces (Virtual Desktops)

This is one of the best productivity features in Linux. Think of it as having multiple monitors without the hardware.

**In AntiX (and most Linux desktops):**
- Look at the bottom panel for workspace switcher
- Click "Workspace 2" — the screen goes empty
- Open an app there — it's on workspace 2 only
- Click "Workspace 1" — your first apps are still there

**Use case:**
```
Workspace 1: Browser (research)
Workspace 2: LibreOffice Writer (writing your report)
Workspace 3: File manager + Terminal (organizing files)
Workspace 4: Email (communication)
```

Nothing overlaps. No alt-tabbing through 20 windows.

**Keyboard shortcut:** Ctrl+Alt+Right/Left arrow switches workspaces.

> **Try:** Open Firefox in workspace 1. Switch to workspace 2, open the file manager. Switch to workspace 3, open a terminal. Practice switching between them.

---

## Part 6 — Keyboard Shortcuts (Desktop)

These work in most Linux desktops:

| Shortcut | Action |
|----------|--------|
| Alt+Tab | Switch between windows |
| Ctrl+Alt+Right/Left | Switch workspace |
| Win/Super key | Open application menu |
| Alt+F2 | Run a command (type `firefox` to launch Firefox) |
| Ctrl+Alt+T | Open terminal (in many distros) |
| Alt+F4 | Close current window |
| Print Screen | Take screenshot |
| Ctrl+Alt+Del | Lock screen or logout |

---

## Part 7 — Creating a Daily Workflow

Here's a routine for using Linux every day:

**Morning (5 minutes):**
1. Boot Linux (plug USB, boot, or power on)
2. Check WiFi (if available)
3. Open the file manager

**Working (throughout the day):**
1. Open relevant apps in different workspaces
2. Save work regularly (Ctrl+S — same as Windows)
3. Organize files into folders

**Evening (2 minutes):**
1. Close all applications
2. Eject USB safely (if using Live USB)
3. Shut down properly

---

## Self-Test

1. How do you create a new folder in the file manager?
2. What key shortcut shows hidden files?
3. What is LibreOffice Calc equivalent to in Windows?
4. How do you safely remove a USB drive?
5. How do you switch between workspaces?
6. What key opens the application menu?

---

## Homework

1. Create this folder structure in your home directory:
```
school/
├── notes/
├── assignments/
├── projects/
│   └── linux-course/
└── downloads/
```

2. Open LibreOffice Writer and write a short paragraph about what you've learned so far. Save it as `week4-reflection.odt` in `school/notes/`.

3. Practice workspaces:
   - Workspace 1: Firefox (open a page)
   - Workspace 2: File manager (navigate to your school folder)
   - Workspace 3: LibreOffice
   - Switch between them using Ctrl+Alt+arrow keys

4. Change your desktop wallpaper to something you like.

5. Plug in a USB (if you have one), browse its files, and safely eject it.

6. Find and open the Calculator, the screenshot tool, and the text editor. Know where they are.
