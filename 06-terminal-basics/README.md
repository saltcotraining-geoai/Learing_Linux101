# Week 6 — Your First Steps in the Terminal

**Goal:** Open the terminal, understand the prompt, and move around the filesystem.

**Why now?** You've used the file manager (GUI) for two weeks. Now we learn the terminal — the superpower that makes Linux faster and more powerful than clicking.

---

## Part 1 — What Is the Terminal?

The terminal is a text-based interface to your computer. Instead of clicking icons, you type commands.

**Think of it this way:**
- **File manager (GUI):** Like walking through a city looking at street signs
- **Terminal (CLI):** Like having a helicopter and a GPS — faster, higher view, more control

Open the terminal:
- Click the terminal icon on the panel
- OR Menu → System → Terminal
- OR right-click in the file manager → "Open Terminal Here"

---

## Part 2 — The Prompt

You'll see something like:

```
student@antix:~$
```

Let's decode this:

```
student   @   antix   :   ~   $
   │           │           │   │
   │           │           │   └── "I'm a normal user" (# would mean admin)
   │           │           └────── Current directory (~ = home)
   │           └────────────────── Computer name
   └────────────────────────────── Your username
```

The prompt tells you:
- **Who** you are (student)
- **Where** you are (~ = your home folder)
- **Your status** ($ = normal user, # = admin)

---

## Part 3 — Your First Command: Where Am I? (pwd)

Type this and press Enter:

```bash
pwd
```

You'll see: `/home/student` (or whatever your username is)

`pwd` = **P**rint **W**orking **D**irectory. It shows your current location in the filesystem.

Every time you're lost, type `pwd`. It's your compass.

> **Try:** Open a terminal. Type `pwd`. Now open a file manager. Navigate to the same folder. They show the same location — one with text, one with icons.

---

## Part 4 — What's Here? (ls)

```bash
ls
```

`ls` = **L**i**s**t the files in the current folder.

Try with flags:

```bash
ls -l      # Long format — shows details (size, date, permissions)
ls -a      # All files — including hidden ones (starting with dot)
ls -la     # Combine both — detailed view of everything
```

Compare the output of each. What new info does `-l` add? What does `-a` reveal?

**Note:** Hidden files (starting with `.`) are usually configuration files. Your file manager hides them by default. The terminal shows them if you ask.

> **Try:** Run `ls` in your home folder. Run `ls -la`. Spot the hidden files. How many are there?

---

## Part 5 — Understanding the Filesystem Tree

Linux has ONE big tree starting at `/` (called **root**). No C: drive, no D: drive — just `/`.

Navigate to the root:

```bash
cd /
```

Now list what's there:

```bash
ls
```

You'll see directories like:

| Directory | What's stored there |
|-----------|-------------------|
| `/bin` | Essential programs (ls, cp, mv live here) |
| `/home` | Every user's personal folder |
| `/etc` | System configuration files |
| `/var` | Data that changes (logs, databases) |
| `/tmp` | Temporary files (deleted on reboot) |
| `/media` | USB drives and external disks |
| `/usr` | Most of your programs and files |

**Windows translation:**
- Your home folder `/home/student` = `C:\Users\YourName`
- `/etc` = System settings (like Control Panel)
- `/media` = This PC → USB drive
- `/tmp` = Temporary files

---

## Part 6 — Moving Around (cd)

`cd` = **C**hange **D**irectory.

```bash
cd /home
pwd          # Verify you're in /home
ls           # See what's here (probably just your home folder)
```

```bash
cd /etc
pwd
ls
```

Go back home:

```bash
cd
```

Or:

```bash
cd ~
```

The `~` is a shortcut for "my home folder."

**Navigation shortcuts:**

| Command | Where you go |
|---------|-------------|
| `cd /` | Root of the filesystem |
| `cd ~` or `cd` | Your home folder |
| `cd ..` | Up one folder (parent) |
| `cd .` | Nowhere (current folder) |
| `cd -` | The previous folder you were in |
| `cd /etc/apt` | Go directly there (absolute path) |
| `cd Documents` | Go to Documents inside current folder (relative path) |

> **Try:** Start at home. Go to `/var/log`. Check with `pwd`. Go back to home with `cd ~`. Go back to `/var/log` with `cd -`. Now go up one with `cd ..`. Where are you?

---

## Part 7 — Making Folders (mkdir)

```bash
cd ~
mkdir linux-course
ls
```

You just created a folder called `linux-course` in your home directory.

Create multiple folders at once:

```bash
mkdir projects notes downloads
ls
```

Create nested folders (folders inside folders):

```bash
mkdir -p linux-course/weeks/week6
```

The `-p` flag creates parent folders automatically — it's like saying "make sure this path exists."

Check your work:

```bash
ls -R linux-course/
```

The `-R` flag means "recursive" — show everything inside recursively.

> **Try:** Create this folder structure: `practice/terminal/exercises`. Use `mkdir -p` for a single command.

---

## Part 8 — Absolute vs Relative Paths

There are two ways to tell the computer where something is:

**Absolute path:** Starts from root `/` — the full address.

```
/home/student/linux-course/notes.txt
```

**Relative path:** Starts from where you are right now.

| If you're in... | This relative path... | Means... |
|----------------|---------------------|----------|
| `/home/student` | `Documents` | `/home/student/Documents` |
| `/home/student` | `../etc` | `/etc` |
| `/home/student/linux-course` | `../notes` | `/home/student/notes` |

**Example:**

```bash
# You're in /home/student
cd Documents           # Relative — goes to /home/student/Documents

cd /home/student/Documents  # Absolute — goes to the same place
```

Both work. Use whichever is easier.

---

## Part 9 — Connecting Terminal to File Manager

Open the file manager and the terminal side by side:

1. Terminal: `cd /home/student` and `ls -la`
2. File manager: Navigate to the same folder

See how both show the same files? One with text, one with icons.

The terminal is not a separate world — it's another way to interact with the same files.

---

## Self-Test

1. What does `pwd` show you?
2. What's the difference between `/` and `~`?
3. What flag for `ls` shows hidden files?
4. How do you go up one folder in the terminal?
5. What command creates a new folder?
6. What does `cd -` do?

---

## Homework

1. Open a terminal and run `pwd`. What directory are you in?
2. Run `ls -la` in your home folder. How many hidden files do you see? (Hint: files starting with `.`)
3. Navigate to `/` and list the directories there. How many do you recognize from this lesson?
4. Navigate to `/var/log` and back home using `cd -`.
5. Create a folder called `linux-course/terminal-practice` using `mkdir -p`.
6. Open the file manager and navigate to the same folders you visited in the terminal. See how both tools show the same thing.
7. **Bonus:** Type `tree ~` — if it's installed, it shows your home folder visually as a tree. If not, don't worry, we'll install it later.
