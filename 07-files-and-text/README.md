# Week 7 — Working With Files and Text in the Terminal

**Goal:** Create, copy, move, rename, delete, and edit files — all from the terminal.

---

## Part 1 — Creating Files (touch)

In the file manager, you right-click → "Create New" → "Empty File". In the terminal:

```bash
cd ~/linux-course
touch readme.txt
ls
```

`touch` creates an empty file. If the file already exists, it updates its timestamp (like "last modified").

Create multiple files at once:

```bash
touch notes.txt todo.txt ideas.txt
ls
```

> **Try:** Create 5 files in a new `practice` folder: `file1.txt` through `file5.txt`.

---

## Part 2 — Viewing Files (cat, less, head, tail)

Now let's put some text in a file and view it:

```bash
echo "Hello Linux! This is my first file." > readme.txt
cat readme.txt
```

The `>` symbol **redirects** the output of `echo` into the file. If the file exists, it overwrites it. If not, it creates it.

**Append to a file** (add to the end, don't overwrite):

```bash
echo "This is a second line." >> readme.txt
cat readme.txt
```

**Viewing files:**

```bash
cat readme.txt          # Show entire file (good for short files)

head readme.txt         # Show first 10 lines
head -5 readme.txt      # Show first 5 lines

tail readme.txt         # Show last 10 lines
tail -3 readme.txt      # Show last 3 lines
```

> **Try:** Use `cat` to view `/etc/passwd`. Use `head -5` to see just the first 5 lines. Use `tail -5` to see the last 5. Use `wc -l /etc/passwd` to count total lines.

---

## Part 3 — Copying Files (cp)

```bash
cp readme.txt readme_backup.txt
ls
```

Now you have two identical files.

**Copy to a different folder:**

```bash
mkdir backups
cp readme.txt backups/
ls backups/
```

**Copy a folder and everything inside:**

```bash
cp -r backups/ backups_copy/
```

The `-r` flag means **recursive** — include everything inside.

> **Try:** Copy `readme.txt` to a new file called `notes-v2.txt`. Then copy `notes-v2.txt` into your `backups/` folder.

---

## Part 4 — Moving and Renaming (mv)

`mv` does double duty. Same command for both:

**Rename a file:**

```bash
mv readme.txt myreadme.txt
ls
```

**Move a file to another folder:**

```bash
mv notes.txt backups/
ls backups/
```

**Move and rename in one step:**

```bash
mv backups/notes.txt backups/notes-backup.txt
```

> **Try:** Rename `todo.txt` to `tasks.txt`. Then move `tasks.txt` into the `backups/` folder.

---

## Part 5 — Deleting Files (rm)

**WARNING: Linux has no Trash Bin in the terminal. `rm` is permanent.**

```bash
rm ideas.txt
ls
```

Gone. Forever.

**Delete an empty folder:**

```bash
rmdir empty_folder
```

**Delete a folder with everything inside:**

```bash
rm -r backups_copy/
```

The `-rf` version is more powerful (and more dangerous):

```bash
rm -rf folder_name   # Force delete — no confirmation, no questions
```

**The commands you should NEVER run:**

```bash
rm -rf /          # Deletes EVERYTHING on the system
rm -rf ~          # Deletes your entire home folder
rm -rf .          # Deletes the current folder
```

These are not exaggerations. These commands will destroy your system.

> **Try:** Create a temporary folder called `test-delete/`, put a couple files inside, then delete the whole folder with `rm -r`.

---

## Part 6 — Editing Text Files (nano)

The simplest terminal text editor is `nano`.

```bash
cd ~/linux-course
nano journal.txt
```

Inside nano, the bottom of the screen shows shortcuts:

| Key | Action |
|-----|--------|
| Just type | Insert text |
| Arrow keys | Move cursor |
| Ctrl+O | Save (then press Enter to confirm filename) |
| Ctrl+X | Exit |
| Ctrl+W | Search for text |
| Ctrl+K | Cut (delete) the current line |
| Ctrl+U | Paste (uncut) the line |
| Ctrl+G | Show help (then Ctrl+X to close help) |

> **Try:** Open nano and write 3 sentences about something you learned this week. Save it as `week7-journal.txt` and exit. Then use `cat` to read it back.

---

## Part 7 — Wildcards (Globbing)

`*` matches any characters. `?` matches exactly one character.

```bash
cd ~/linux-course
touch report-2024.docx report-2025.docx notes.txt data.csv image.png

# List all .txt files
ls *.txt

# List all files starting with "report"
ls report*

# List all files with "2024" in the name
ls *2024*

# List files with exactly 4 characters before .txt
ls ?.txt   # Won't match anything yet
touch a.txt b.txt
ls ?.txt   # Now it matches a.txt and b.txt
```

Wildcards are incredibly useful when working with many files at once.

> **Try:** Create files: `photo1.jpg`, `photo2.jpg`, `photo10.jpg`, `document.doc`. Use wildcards to: (1) list all photos, (2) list all .jpg files, (3) list all files with "photo" in the name.

---

## Part 8 — Putting It All Together: A Real Workflow

Let's do a real task that combines everything:

**Task: Organize a messy downloads folder**

```bash
# Step 1: Create a messy folder
mkdir -p messy_downloads && cd messy_downloads
touch report.pdf photo.jpg notes.txt data.csv script.py image.png archive.zip song.mp3

# Step 2: Create organized folders
mkdir documents images scripts archives

# Step 3: Move files to their proper places
mv *.pdf documents/
mv *.jpg *.png images/
mv *.py scripts/
mv *.zip *.gz archives/

# Step 4: Check the result
ls -R
```

You just organized 8 files in 3 commands. In the file manager, this would take 8 drag-and-drop operations.

---

## Self-Test

1. How do you create an empty file in the terminal?
2. What's the difference between `cp` and `mv`?
3. How do you delete a folder and everything inside it?
4. What does `>` do when writing a command?
5. How do you save and exit nano?
6. What wildcard matches all `.jpg` files?

---

## Homework

1. Create a folder `~/linux-course/week7-practice/`. Inside it, create files: `letter.txt`, `number.txt`, `symbol.txt`.
2. Copy `letter.txt` to `message.txt`. Rename `number.txt` to `digits.txt`. Delete `symbol.txt`.
3. Create a subfolder `backup/` and copy all remaining files into it.
4. Use `nano` to create a file called `shopping-list.txt` with 5 items. Save and exit.
5. Use `cat` to read your shopping list. Use `echo` to add a 6th item with `>>`.
6. Create 10 files named `doc1.txt` through `doc10.txt`. Delete `doc5.txt` through `doc10.txt` in a single command (hint: use `rm doc*.txt`).
