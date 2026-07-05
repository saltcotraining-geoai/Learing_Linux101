# Linux 101 — Quick Reference

## File System (Week 6)
| Command | What it does |
|---------|-------------|
| `pwd` | Where am I? |
| `ls` | List files |
| `ls -la` | List all files (including hidden) with details |
| `cd folder` | Go into a folder |
| `cd ..` | Go up one folder |
| `cd ~` or `cd` | Go to your home folder |
| `mkdir folder` | Create a folder |
| `mkdir -p a/b/c` | Create nested folders |

## File Operations (Week 7)
| Command | What it does |
|---------|-------------|
| `touch file.txt` | Create empty file |
| `cp source dest` | Copy a file |
| `cp -r source/ dest/` | Copy a folder |
| `mv old new` | Rename or move a file |
| `rm file.txt` | Delete file (permanent — no trash!) |
| `rm -r folder/` | Delete folder and everything inside |
| `nano file.txt` | Edit a text file (Ctrl+O = save, Ctrl+X = exit) |
| `cat file.txt` | Show entire file |
| `head -5 file.txt` | Show first 5 lines |
| `tail -5 file.txt` | Show last 5 lines |
| `less file.txt` | Browse page by page (q to quit) |

## Searching & Pipes (Week 8)
| Command | What it does |
|---------|-------------|
| `grep "text" file` | Find lines containing "text" |
| `grep -c "text" file` | Count matching lines |
| `grep -i "text" file` | Case-insensitive search |
| `grep -v "text" file` | Show lines NOT matching |
| `grep -r "text" .` | Search all files in all subfolders |
| `wc -l file` | Count lines |
| `find ~ -name "*.txt"` | Find files by name |
| `command1 \| command2` | Send output of command1 into command2 |
| `>` | Save output to file (overwrite) |
| `>>` | Save output to file (append) |

## Permissions (Week 9)
| Command | What it does |
|---------|-------------|
| `chmod +x script.sh` | Make file executable |
| `chmod 644 file` | Owner writes, others read (normal files) |
| `chmod 755 file` | Owner full, others read/execute (scripts/folders) |
| `chmod 700 file` | Only owner can access (private) |
| `sudo command` | Run as administrator |

## Processes (Week 9)
| Command | What it does |
|---------|-------------|
| `ps aux` | Show all running processes |
| `ps aux \| grep firefox` | Find a specific process |
| `top` | Live process view (q to quit) |
| `kill PID` | Stop a process by ID |
| `kill -9 PID` | Force stop (when polite fails) |
| `command &` | Run in background |
| `jobs` | List background jobs |
| `nohup command &` | Run after closing terminal |

## Scripting (Week 10)
```bash
#!/bin/bash
name="Student"
echo "Hello $name"
echo "First arg: $1"
if [ -f "$1" ]; then echo "File exists"; fi
for i in 1 2 3; do echo "$i"; done
```

## Installing Software (Week 5)
| Command | What it does |
|---------|-------------|
| `sudo apt update` | Refresh package list |
| `sudo apt install package` | Install a program |
| `sudo apt remove package` | Uninstall |
| `sudo apt upgrade` | Update everything |
| `apt search keyword` | Find software |

## Shortcuts
| Key | What it does |
|-----|-------------|
| Tab | Auto-complete (use it!) |
| Up/Down | Previous commands |
| Ctrl+C | Cancel current command |
| Ctrl+D | Exit terminal |
| Ctrl+L | Clear screen |
| Ctrl+Alt+T | Open terminal (most distros) |
| Ctrl+Alt+Arrow | Switch workspace |
