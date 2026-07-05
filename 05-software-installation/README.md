# Week 5 — Installing Software: The Package Manager

**Goal:** Learn how to install, update, and remove software on Linux — with and without internet.

---

## Part 1 — How Software Installation Works on Linux

On Windows, you download `.exe` files from websites and run them.
On Linux, you use a **package manager** — like an app store built into the system.

**The package manager:**
- Connects to **repositories** (servers full of software)
- Downloads the software for you
- Also downloads any **dependencies** (other pieces the software needs)
- Installs everything in the right places

**No need to search websites.** Almost all software is in the repositories.

---

## Part 2 — Meet APT (Advanced Package Tool)

AntiX, Ubuntu, and Debian all use **APT** — the most common package manager.

Open a terminal (Menu → Terminal). We'll use commands here, but don't worry — I'll explain every one.

**First, some terminology:**

| Command | What it does |
|---------|-------------|
| `apt update` | Refresh the list of available software (needs internet) |
| `apt install <package>` | Download and install a program |
| `apt remove <package>` | Uninstall a program |
| `apt search <keyword>` | Search for software by keyword |
| `apt upgrade` | Update all installed software to the latest version |
| `apt show <package>` | Show information about a package |

**All these commands need `sudo`** because installing software is a system-wide change.

---

## Part 3 — Installing Software (With Internet)

If you have internet access:

```bash
# Step 1: Update the package list
sudo apt update

# Step 2: Install software
sudo apt install firefox
sudo apt install libreoffice
sudo apt install geany      # A nice text editor
```

**Installing multiple things at once:**

```bash
sudo apt install vlc gimp audacious
```

**Searching for software:**

```bash
apt search "chess"
apt search "image editor"
```

**Getting information about a package:**

```bash
apt show firefox
```

> **Try (if you have internet):** Open the terminal. Run `sudo apt update`. Then install `sl` (a fun program that makes a train cross your terminal). Run it with `sl`.

---

## Part 4 — Installing Software (Without Internet — Offline Mode)

This is critical for our off-grid classroom. Here's how to get software without internet.

### Method 1: USB Package Cache (Instructor Preps This)

The instructor prepares a USB with cached packages:

```bash
# On a machine WITH internet, the instructor runs this:
sudo apt update
sudo apt install --download-only qgis
sudo apt install --download-only python3-pip
# The downloaded .deb files are in /var/cache/apt/archives/
```

Then copies them to a USB:

```bash
cp /var/cache/apt/archives/*.deb /media/usb/packages/
```

In class, students install from the USB:

```bash
# Mount the USB
# Navigate to the packages folder
cd /media/usb/packages

# Install all .deb packages
sudo dpkg -i *.deb
```

### Method 2: Offline Repo on a Local Server

For classrooms with multiple computers connected by a switch (no internet needed):

1. One computer acts as a **local repository server** (pre-loaded with packages)
2. All other computers connect to it over the local network
3. `apt update` reads from the local server instead of the internet

This requires setup by the instructor but works perfectly offline.

### Method 3: AppImages (Portable Applications)

AppImages are "run anywhere" applications — no installation needed.

- Download one `.AppImage` file
- Make it executable: `chmod +x program.AppImage`
- Double-click to run

**Popular GIS AppImages:** QGIS is available as an AppImage!

> **For this course:** Your instructor will provide a USB with essential software packages pre-loaded. You'll install from that USB during class.

---

## Part 5 — Removing Software

```bash
# Remove a program
sudo apt remove program-name

# Remove the program AND its settings files
sudo apt purge program-name

# Remove unused dependencies (cleanup)
sudo apt autoremove
```

> **Try:** Install `gnome-chess` (if you have internet), play with it, then remove it with `sudo apt remove gnome-chess`.

---

## Part 6 — Updating Your System

Keep your system secure and up to date:

```bash
sudo apt update       # Refresh package list
sudo apt upgrade      # Actually upgrade everything
```

When you run `upgrade`, you'll see a list of packages to be updated. Type `Y` to confirm.

---

## Part 7 — Software That Comes Pre-Installed

Your Linux system already has a lot of software. Here's what you can use without installing anything:

| Category | Program | What it does |
|----------|---------|-------------|
| Web browser | Firefox | Browse the internet |
| Office | LibreOffice | Documents, spreadsheets, presentations |
| Text editor | Mousepad / Geany | Write notes, code, scripts |
| Terminal | Various | The command line (we'll use this a lot) |
| Image viewer | Ristretto | Look at photos |
| PDF viewer | Document Viewer | Read PDF files |
| Calculator | Calculator | Do math |
| File manager | Thunar / PCManFM | Browse files |
| Screenshot | Screenshot tool | Capture the screen |

You can do almost everything with these. In the next weeks, we'll add more.

---

## Part 8 — The Synaptic Package Manager (GUI)

If you prefer clicking over typing to install software:

```bash
sudo apt install synaptic
```

Then launch it from the menu (Menu → System → Synaptic Package Manager).

You get a graphical interface where you can:
- Search for packages
- Click to mark for installation
- Click "Apply" to install

It shows the same `apt` system underneath, just with a visual interface.

---

## Self-Test

1. What command installs a package called `vlc`?
2. What does `sudo apt update` do?
3. What's the difference between `apt remove` and `apt purge`?
4. How can the instructor provide software to a classroom without internet?
5. What is an AppImage?
6. What command upgrades all installed software?

---

## Homework

1. **If you have internet:** Open the terminal and run `sudo apt update`. Then install `cowsay` and run `cowsay "Linux is fun"`.
2. **If offline:** Ask your instructor for the package USB. Install `geany` (a text editor) from the USB.
3. Open Synaptic (if installed) and browse the available packages. Find one that looks interesting.
4. Run `apt search education` — what educational software is available?
5. **Think:** What's one piece of software you wish you had? Search for it in the repositories. Is it available on Linux?
