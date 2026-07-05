# Week 10 — Automating Tasks With Shell Scripts

**Goal:** Write simple scripts to automate repetitive tasks. This is the bridge to Python and beyond.

---

## Part 1 — What Is a Script?

A script is a file containing commands that run in sequence. Instead of typing 10 commands one by one, put them in a file and run the file.

Think of it like a recipe:
```
Recipe:  "Boil water, add pasta, cook 10 minutes, drain"
Script:  "ls, cd project, python3 process.py, cp result output/"
```

---

## Part 2 — Your First Script

```bash
cd ~/linux-course
nano first-script.sh
```

Type this:

```bash
#!/bin/bash
echo "=== My First Script ==="
echo "Hello from Linux!"
echo "Today is:"
date
echo "I am:"
whoami
echo "I am here:"
pwd
```

Save (Ctrl+O) and exit (Ctrl+X).

Now run it:

```bash
chmod +x first-script.sh
./first-script.sh
```

The `#!/bin/bash` on line 1 is the **shebang**. It tells the system to use the bash interpreter. Every bash script starts with this.

> **Try:** Add a few more lines to your script — show disk space (`df -h`), show memory (`free -h`), show uptime (`uptime`). Run it again.

---

## Part 3 — Variables

Variables store data for reuse:

```bash
nano variables.sh
```

```bash
#!/bin/bash
name="Maria"
course="Linux 101"
year=2024

echo "Student: $name"
echo "Course: $course"
echo "Year: $year"
```

Rules:
- No spaces around `=` (WRONG: `name = "Maria"`)
- Use `$` to get the value (like `$name`)
- Use quotes for text with spaces

**Capturing command output:**

```bash
#!/bin/bash
user=$(whoami)
location=$(pwd)
files=$(ls | wc -l)

echo "User: $user"
echo "Location: $location"
echo "Files here: $files"
```

The `$(command)` syntax runs the command and stores its output.

> **Try:** Create a script that stores your name, today's date, and the number of files in your home folder in variables, then prints them all.

---

## Part 4 — Reading Input

Make scripts interactive:

```bash
nano greet.sh
```

```bash
#!/bin/bash
echo "What is your name?"
read name
echo "Nice to meet you, $name!"
echo "How old are you?"
read age
echo "$age years old — great age!"
```

> **Try:** Create a script that asks for a filename, then runs `ls -l` on that file.

---

## Part 5 — Conditionals (if/else)

```bash
nano check-number.sh
```

```bash
#!/bin/bash
echo "Enter a number:"
read number

if [ "$number" -gt 10 ]; then
    echo "Greater than 10"
elif [ "$number" -eq 10 ]; then
    echo "Exactly 10"
else
    echo "Less than 10"
fi
```

**Number comparisons:**

| Operator | Meaning |
|----------|---------|
| `-eq` | Equal |
| `-ne` | Not equal |
| `-gt` | Greater than |
| `-lt` | Less than |
| `-ge` | Greater or equal |
| `-le` | Less or equal |

**File tests (very useful):**

```bash
#!/bin/bash
echo "Enter a filename:"
read filename

if [ -f "$filename" ]; then
    echo "$filename exists"
    echo "Size: $(du -h "$filename" | cut -f1)"
elif [ -d "$filename" ]; then
    echo "$filename is a directory"
    echo "Contents:"
    ls "$filename"
else
    echo "$filename does not exist"
fi
```

| Test | True if... |
|------|-----------|
| `-f file` | File exists |
| `-d dir` | Directory exists |
| `-e path` | File or directory exists |
| `-s file` | File exists and is not empty |

> **Try:** Create a script that asks for a path and tells you whether it's a file, directory, or doesn't exist.

---

## Part 6 — Loops (for)

Repeat an action many times:

```bash
nano loop-for.sh
```

```bash
#!/bin/bash
echo "Counting:"
for i in 1 2 3 4 5; do
    echo "Number: $i"
done
```

**Loop over files:**

```bash
#!/bin/bash
for file in *.txt; do
    echo "Text file: $file has $(wc -l < "$file") lines"
done
```

**Loop with a range:**

```bash
#!/bin/bash
for i in {1..10}; do
    echo "Square of $i is $((i * i))"
done
```

> **Try:** Write a script that loops through all `.sh` files in the current folder and makes them executable with `chmod +x`.

---

## Part 7 — While Loops

```bash
nano countdown.sh
```

```bash
#!/bin/bash
echo "Countdown from:"
read count

while [ "$count" -gt 0 ]; do
    echo "$count..."
    sleep 1
    count=$((count - 1))
done

echo "Go!"
```

> **Try:** Create a countdown script from 10 to 1 that prints "Blast off!" at the end.

---

## Part 8 — Command-Line Arguments

Pass data to your script when you run it:

```bash
nano args.sh
```

```bash
#!/bin/bash
echo "Script name: $0"
echo "First argument: $1"
echo "Second argument: $2"
echo "Number of arguments: $#"
echo "All arguments: $@"
```

Run it:

```bash
./args.sh hello world 42
```

**Real use — a flexible file inspector:**

```bash
#!/bin/bash
if [ "$#" -eq 0 ]; then
    echo "Usage: $0 <filename>"
    exit 1
fi

file="$1"
if [ -f "$file" ]; then
    echo "File: $file"
    echo "Size: $(du -h "$file" | cut -f1)"
    echo "Lines: $(wc -l < "$file")"
    echo "First 3 lines:"
    head -3 "$file"
else
    echo "File not found: $file"
    exit 1
fi
```

---

## Part 9 — Exit Codes

Every command returns a number when it finishes:
- `0` = success
- Anything else = error

```bash
ls /existing
echo $?    # 0

ls /nonexistent
echo $?    # 2 (file not found)
```

Scripts use this to check if commands succeeded:

```bash
#!/bin/bash
grep "$1" /etc/passwd
if [ "$?" -eq 0 ]; then
    echo "User found!"
else
    echo "User not found."
    exit 1
fi
```

---

## Part 10 — A Real Automation Script

Let's combine everything into something useful:

```bash
nano backup-script.sh
```

```bash
#!/bin/bash

# Backup script — copies files to a timestamped folder

source_dir="$HOME/linux-course"
backup_dir="$HOME/backups"
date_stamp=$(date +%Y-%m-%d_%H-%M)
dest="$backup_dir/backup_$date_stamp"

echo "=== Backup Script ==="
echo "Source: $source_dir"
echo "Destination: $dest"

if [ ! -d "$source_dir" ]; then
    echo "Error: Source directory not found"
    exit 1
fi

mkdir -p "$dest"
cp -r "$source_dir"/* "$dest/"
echo "Backup complete. Files copied: $(ls "$dest" | wc -l)"
```

This script:
1. Sets source and destination variables
2. Creates a timestamped backup folder
3. Checks if the source exists
4. Copies all files with a progress message

---

## Self-Test

1. What does `#!/bin/bash` do at the top of a script?
2. How do you store a command's output in a variable?
3. What's the difference between `for` and `while`?
4. How do you access the first argument passed to a script?
5. What exit code means "success"?
6. What does `$?` represent?

---

## Homework

1. Write a script that prints your name, the date, and your current directory.
2. Write a script that asks the user for their favorite color and says "I like [color] too!"
3. Write a script that takes a filename as an argument and shows whether it exists and how big it is.
4. Write a script that loops through all `.txt` files in the current folder and counts how many lines each has.
5. Write a countdown script from 10 to 1, with "Happy Linux!" at the end.
6. **Challenge:** Write a script that creates a backup of a specified folder with a timestamp (use what we built in Part 10).
