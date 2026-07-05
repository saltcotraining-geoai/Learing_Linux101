# Week 9 — Users, Permissions, and Running Programs

**Goal:** Understand who can do what on a Linux system, and how to manage running programs.

---

## Part 1 — Who Am I? (whoami, id)

```bash
whoami
```

Shows your username. If you installed Linux yourself, this is the name you chose.

```bash
id
```

Shows your user ID, group ID, and what groups you belong to.

```bash
users
```

Shows who is logged into the computer right now (probably just you).

---

## Part 2 — The Permission System

Every file and folder has permissions that control who can read, write, or execute it.

Look at any file:

```bash
cd ~/linux-course
touch testfile
ls -l testfile
```

You'll see: `-rw-r--r--`

This is the **permission string**. Let's decode it:

```
-  r w -   r - -   r - -
│  │      │      │
│  │      │      └── Others (everyone else)
│  │      └───────── Group (users in your group)
│  └──────────────── Owner (you)
└─────────────────── File type (- = file, d = directory)
```

**Each triple:**

| Letter | Permission | Meaning for files | Meaning for directories |
|--------|-----------|------------------|----------------------|
| `r` | Read | See file contents | List files inside |
| `w` | Write | Edit or delete | Create or delete files inside |
| `x` | Execute | Run as a program | Enter the directory (cd) |

So `-rw-r--r--` means:
- **Owner** (you): can read and write
- **Group**: can only read
- **Others**: can only read

---

## Part 3 — Changing Permissions (chmod)

`chmod` = **Ch**ange **Mod**e.

**Symbolic method:**

```bash
chmod u+x testfile    # Add execute permission for user (owner)
chmod g+w testfile    # Add write for group
chmod o-r testfile    # Remove read for others
chmod ugo+rwx testfile # Give everyone everything
```

**Numeric method (faster):**

| Number | Permission | Meaning |
|--------|-----------|---------|
| 7 | rwx | Full access |
| 6 | rw- | Read and write |
| 5 | r-x | Read and execute |
| 4 | r-- | Read only |
| 0 | --- | No access |

Set all three groups at once:

```bash
chmod 644 testfile    # Owner: rw-, Group: r--, Others: r--
chmod 755 testfile    # Owner: rwx, Group: r-x, Others: r-x
chmod 700 testfile    # Only owner can do anything
chmod 600 testfile    # Only owner can read/write
```

**Common settings:**

| Mode | Use case |
|------|----------|
| `644` | Normal files (documents, data) |
| `755` | Scripts, folders |
| `700` | Private files |
| `600` | Sensitive data (passwords, keys) |

> **Try:** Create a file, set it to `chmod 000`, try `cat` to read it. Permission denied! Set it back to `644` and try again. This is how you lock down your files.

---

## Part 4 — Making a Script Executable

When you write a Python or bash script, you need to make it executable before it can run:

```bash
echo 'echo "Hello from a script!"' > myscript.sh
ls -l myscript.sh         # Note: no x in permissions
./myscript.sh             # This will fail: "Permission denied"
chmod +x myscript.sh      # Add execute permission
./myscript.sh             # Now it works!
```

The `./` means "run from the current directory." It's required for security — Linux won't run programs from the current folder automatically.

---

## Part 5 — Sudo (Superuser)

Some commands affect the whole system (installing software, changing system files). These need **root** privileges.

```bash
sudo somecommand
```

`sudo` = **S**uper **U**ser **D**O. It runs one command as the administrator.

```bash
sudo apt update                    # Install software (needs sudo)
sudo apt install sl                # Install a fun package
cat /etc/shadow                    # Permission denied
sudo cat /etc/shadow               # Works — you're admin for this one command
```

**Rules of sudo:**
- Only use it when necessary (when a command fails with "Permission denied")
- Double-check your command before pressing Enter
- With great power comes great responsibility — `sudo rm -rf /` will destroy everything

---

## Part 6 — What Is a Process?

A **process** is simply a running program.

- When you open Firefox → a `firefox` process starts
- When you run `ls` → an `ls` process starts, runs, and finishes
- When you run a Python script → a `python3` process runs

Every process has a **PID** (Process ID number).

---

## Part 7 — Viewing Processes (ps, top)

```bash
ps
```

Shows processes in your current terminal.

```bash
ps aux
```

Shows **a**ll processes from **a**ll users — the full picture.

| Column | What it means |
|--------|---------------|
| USER | Who started it |
| PID | Process ID number |
| %CPU | How much processor it's using |
| %MEM | How much memory it's using |
| COMMAND | The program name |

**Search for specific processes:**

```bash
ps aux | grep firefox     # Is Firefox running?
ps aux | grep python      # Any Python scripts running?
```

**Live process viewer:**

```bash
top
```

Inside `top`:
- `q` to quit
- `M` to sort by memory usage
- `P` to sort by CPU usage
- `u` + username to see one user's processes

---

## Part 8 — Stopping Processes (kill)

If a program freezes:

```bash
# Step 1: Find the process
ps aux | grep stuck-program

# Step 2: Kill it (replace 1234 with actual PID)
kill 1234

# Step 3: If it doesn't respond, force kill
kill -9 1234
```

> **Try:** Open TWO terminals. In terminal 1, run `sleep 300`. In terminal 2, find the sleep process with `ps aux | grep sleep`, then kill it with `kill [PID]`. Watch terminal 1 — the sleep command ends immediately.

---

## Part 9 — Running in Background

Normally, when you run a command, the terminal waits for it to finish. Add `&` to run in the background:

```bash
sleep 60 &          # Run sleep in background, get prompt back
```

```bash
jobs                # See background jobs
fg %1               # Bring job #1 to foreground
bg %1               # Send job #1 back to background
```

**Pause and background:**

1. Run: `sleep 100` (no `&`)
2. Press **Ctrl+Z** — the process pauses
3. Type `bg` — it resumes in the background

**Run after logout (nohup):**

```bash
nohup python3 long-script.py &
```

This keeps running even after you close the terminal. Output goes to `nohup.out`.

---

## Self-Test

1. What does `-rwxr-xr--` mean? Decode it.
2. What `chmod` makes a file readable by everyone but writable only by you?
3. What does `sudo` let you do?
4. What command shows all running processes?
5. How do you stop a frozen program by its PID?
6. What does `&` do at the end of a command?

---

## Homework

1. Create a file, check its permissions, change them to `600`, verify with `ls -l`.
2. Create a simple script `hello.sh` with `echo "Hello"`, make it executable with `chmod +x`, and run it.
3. Read `/etc/shadow` with `sudo`. What do you see?
4. Run `top` — what's the process using the most CPU?
5. Run `sleep 100` in the background (`&`), verify with `jobs`, bring it to foreground with `fg`, cancel with Ctrl+C.
6. Use `ps aux | grep bash` — how many bash processes are running?
