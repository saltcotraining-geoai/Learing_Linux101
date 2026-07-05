# Week 8 — Searching Data and Chaining Commands

**Goal:** Search through files, count things, and connect commands together with pipes.

This is where the terminal becomes truly powerful — doing in one line what would take minutes of clicking.

---

## Part 1 — Reading Files (cat, less, head, tail — Quick Review)

```bash
cd ~/linux-course

# Download or create a sample file
cat > sample-data.txt << EOF
apple
banana
cherry
date
elderberry
fig
grape
honeydew
EOF

cat sample-data.txt        # Show everything
less sample-data.txt       # Browse page by page (Space=next, q=quit)
head -3 sample-data.txt    # First 3 lines
tail -3 sample-data.txt    # Last 3 lines
```

---

## Part 2 — The Superpower: grep

`grep` searches through files for specific text. It's like Ctrl+F but for the whole terminal.

```bash
# Find lines containing "apple"
grep "apple" sample-data.txt

# Case-insensitive search (finds APPLE, Apple, apple)
grep -i "APPLE" sample-data.txt

# Count how many lines match
grep -c "e" sample-data.txt    # How many lines contain the letter e?

# Show line numbers with matches
grep -n "e" sample-data.txt

# Show lines that do NOT match
grep -v "e" sample-data.txt    # Lines without the letter e
```

**Real examples:**

```bash
# Find all users on the system who use bash
grep "/bin/bash" /etc/passwd

# Count how many users exist
wc -l /etc/passwd

# Find lines containing "error" in the system log
grep "error" /var/log/syslog
```

> **Try:** 
> 1. Count how many lines in `/etc/passwd` contain "home"
> 2. Find all lines in `/etc/passwd` that do NOT contain "/bin/bash" (these are system users, not real people)
> 3. Search for "root" in `/etc/passwd` — what do you find?

---

## Part 3 — Counting Lines, Words, and Characters (wc)

`wc` = **W**ord **C**ount

```bash
wc sample-data.txt
```

Output: `8 8 56 sample-data.txt` = 8 lines, 8 words, 56 characters.

Useful flags:

```bash
wc -l sample-data.txt    # Lines only
wc -w sample-data.txt    # Words only
wc -c sample-data.txt    # Characters only
```

> **Try:** Count the total lines in `/etc/passwd`. How many users are on this system?

---

## Part 4 — The Game-Changer: Pipes (`|`)

The pipe `|` takes the output of one command and feeds it as input to the next command.

Think of it as a factory assembly line:

```
[command 1] → | → [command 2] → | → [command 3] → result
```

```bash
# Find lines with "e" and count them
cat sample-data.txt | grep "e" | wc -l
```

This reads the file, keeps only lines with "e", and counts them.

**More examples:**

```bash
# Show only the first 3 lines containing "a"
cat sample-data.txt | grep "a" | head -3

# Count users who use bash
cat /etc/passwd | grep "/bin/bash" | wc -l

# Show the last 2 users who use bash
cat /etc/passwd | grep "/bin/bash" | tail -2
```

Each pipe adds a filter. You can chain as many as you want.

> **Try:** 
> 1. `cat sample-data.txt | grep -i "a" | wc -l` — count lines with A or a
> 2. `cat /etc/passwd | grep -v "/bin/bash" | head -5` — first 5 non-bash users
> 3. `cat sample-data.txt | grep "e" | grep -v "a"` — lines with e but NOT a

---

## Part 5 — Using Pipes With File Redirection

You can send piped output to a file using `>`:

```bash
# Find all bash users and save to a file
cat /etc/passwd | grep "/bin/bash" > bash-users.txt

# Find all non-bash users and save to another file
cat /etc/passwd | grep -v "/bin/bash" > system-users.txt

# Count how many of each
wc -l bash-users.txt system-users.txt
```

**The difference between `|` and `>`:**

| Symbol | What it does |
|--------|-------------|
| `|` | Send output to ANOTHER COMMAND |
| `>` | Send output to A FILE |
| `>>` | Append output TO A FILE (add to end) |

---

## Part 6 — A Closer Look at /etc/passwd

The file `/etc/passwd` stores user accounts. Each line has 7 fields separated by `:`:

```
username:password:UID:GID:description:home:shell
```

Let's explore it:

```bash
# Show the file
cat /etc/passwd

# Count users
wc -l /etc/passwd

# Find real users (with /bin/bash shell)
grep "/bin/bash" /etc/passwd

# Show only usernames (the first field)
cut -d: -f1 /etc/passwd | head -10

# Show users with UID (3rd field) over 1000 (real users)
awk -F: '$3 >= 1000 {print $1}' /etc/passwd
```

The `cut` and `awk` commands extract specific columns. We'll use them more in later weeks.

---

## Part 7 — Sorting Data (sort)

```bash
# Create an unsorted file
cat > numbers.txt << EOF
5
3
8
1
9
2
EOF

# Sort alphabetically
sort numbers.txt

# Sort numerically
sort -n numbers.txt

# Sort in reverse order
sort -n -r numbers.txt
```

**Combined with pipes:**

```bash
# Sort users alphabetically
cut -d: -f1 /etc/passwd | sort

# Count files in current folder, sorted by size
ls -la | sort -k5 -n
```

---

## Part 8 — Finding Files (find)

When you have hundreds of files across many folders:

```bash
# Find files by name in current folder and below
find . -name "*.txt"

# Find files anywhere in your home
find ~ -name "*.txt"

# Case-insensitive search
find ~ -iname "*.TXT"

# Find only directories
find . -type d

# Find only files
find . -type f

# Find files modified in the last day
find ~ -name "*.txt" -mtime -1

# Find files larger than 1MB
find ~ -size +1M
```

> **Try:** 
> 1. `find ~ -name "*.txt"` — how many text files are in your home?
> 2. `find /var/log -name "*.log"` — what log files exist?
> 3. `find ~ -type d` — what directories do you have?

---

## Part 9 — Connecting It All

Here's a real data-analysis pipeline using everything you learned:

```bash
# Task: Find all bash users, sort them alphabetically, show first 5
cat /etc/passwd | grep "/bin/bash" | cut -d: -f1 | sort | head -5
```

Breakdown:
1. `cat /etc/passwd` — read the user database
2. `grep "/bin/bash"` — keep only real users (not system accounts)
3. `cut -d: -f1` — extract just the usernames
4. `sort` — sort them alphabetically
5. `head -5` — show only the first 5

**One pipeline. Five operations. Instant result.**

---

## Self-Test

1. What does `grep` do?
2. How do you count matching lines with grep?
3. What does the pipe `|` do?
4. How do you save grep output to a file?
5. What's the difference between `>` and `>>`?
6. How would you count all users on the system?

---

## Homework

1. Count how many lines are in `/etc/passwd`. That's how many user accounts exist.
2. Use `grep` to find all lines containing "nobody" or "root" in `/etc/passwd`.
3. Use pipes to: read `/etc/passwd`, find lines with "/bin/bash", cut to show only usernames, sort them, and save to a file called `real-users.txt`.
4. Use `find` to locate all `.conf` files in `/etc`. How many are there?
5. Create a file with 10 random words (one per line). Use `sort` to sort them alphabetically. Use `grep -c` to count how many contain the letter "e".
