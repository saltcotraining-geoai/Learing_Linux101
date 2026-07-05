# Week 12 — Bridge to Python and PyQGIS

**Goal:** Write your first Python script, and connect it to the Linux skills you've learned. This is the doorway to full GIS automation.

---

## Part 1 — Why Python + Linux + QGIS?

Python is the language that connects everything:

```
Linux (this course)
    ↓ You are here
Python (basic scripts)
    ↓
PyQGIS (Python controlling QGIS)
    ↓
Automation, analysis, your own tools
```

With Python, you can:
- Process 1,000 files automatically (not one by one)
- Run QGIS algorithms from the terminal
- Build your own GIS tools
- Analyze data that's too big for spreadsheets

---

## Part 2 — Python on Linux

Python comes pre-installed on almost every Linux system.

Check:

```bash
python3 --version
```

You'll see something like `Python 3.11.x`.

Run Python interactively:

```bash
python3
```

You'll see `>>>` — this is Python's prompt. Type:

```python
print("Hello from Python!")
2 + 2
exit()
```

But usually, you'll write Python scripts in files, not in the interactive prompt.

---

## Part 3 — Your First Python Script

```bash
cd ~/linux-course
nano hello.py
```

```python
#!/usr/bin/python3
print("Hello from Python!")
name = "Student"
print(f"My name is {name}")
```

Save and run:

```bash
python3 hello.py
```

Note: Python scripts don't need `chmod +x` to run with `python3`. But if you want to run them like commands (like `./hello.py`), you do need the execute permission:

```bash
chmod +x hello.py
./hello.py
```

---

## Part 4 — Reading a CSV File (Connecting to Our Data)

Let's read the `stations.csv` we've been using all course:

```bash
nano read-stations.py
```

```python
#!/usr/bin/python3

# Open and read the stations CSV file
with open("data/stations.csv") as f:
    lines = f.readlines()

# Print the header
header = lines[0].strip()
print(f"Columns: {header}")
print("---")

# Print each station
for line in lines[1:]:
    name, lat, lon, elevation, region = line.strip().split(",")
    print(f"{name:15s} | Lat: {lat:7s} | Lon: {lon:7s} | Elev: {elevation:5s}m | {region}")
```

Run it from the `Learning_Linux101/` directory:

```bash
python3 read-stations.py
```

**Notice what's familiar from the terminal:**
- Opening a file (like `cat`)
- Looping through lines (like `for` in bash)
- Splitting by comma (like `cut -d,`)
- Printing formatted output

---

## Part 5 — Linux Commands Inside Python

Python can run Linux commands:

```python
#!/usr/bin/python3
import os

# Run a Linux command
os.system("echo 'Hello from Python running a Linux command'")

# Get the output of a Linux command
output = os.popen("ls -la").read()
print("Files in current directory:")
print(output)

# Use grep from Python
result = os.popen("grep 'CAR' data/stations.csv").read()
print("Stations in CAR:")
print(result)
```

This is the bridge — Python running the same commands you've been typing for 11 weeks.

---

## Part 6 — Why PyQGIS?

**PyQGIS** is the Python interface for QGIS. It lets you control QGIS from scripts.

With PyQGIS you can:

```python
# Load a shapefile into QGIS (from Python)
qgis.utils.iface.addVectorLayer("data/shapefiles/roads.shp", "roads", "ogr")

# Run a processing algorithm (from Python)
processing.run("native:buffer", {
    'INPUT': 'roads.shp',
    'DISTANCE': 100,
    'OUTPUT': 'roads_buffer.shp'
})

# Export a map automatically
project = QgsProject.instance()
project.write("my_map.qgz")
```

You don't need to install anything extra — PyQGIS comes with QGIS.

---

## Part 7 — A Real PyQGIS Workflow

Here's what a real automation looks like (bash + Python + QGIS):

**Bash script that calls a Python script that uses PyQGIS:**

```bash
#!/bin/bash
# File: run-analysis.sh

echo "=== GIS Analysis Pipeline ==="
echo "Step 1: Prepare data..."
cp data/stations.csv analysis/
cp data/shapefiles/*.shp analysis/

echo "Step 2: Run Python analysis..."
python3 scripts/analyze.py --input analysis/ --output results/

echo "Step 3: Open results in QGIS..."
qgis results/output_map.qgz
```

And the Python script:

```python
#!/usr/bin/python3
# File: scripts/analyze.py

import sys
import os

# Get command line arguments (like bash arguments!)
input_dir = sys.argv[1] if len(sys.argv) > 1 else "."
output_dir = sys.argv[2] if len(sys.argv) > 2 else "./output"

# Make sure output exists (like mkdir -p)
os.makedirs(output_dir, exist_ok=True)

# Count files (like find | wc -l)
shp_files = [f for f in os.listdir(input_dir) if f.endswith(".shp")]
print(f"Found {len(shp_files)} shapefiles to process")

# Process each file (like a bash for loop)
for shp in shp_files:
    name = os.path.splitext(shp)[0]
    print(f"  Processing {name}...")

print(f"\nDone! Results in {output_dir}")
```

---

## Part 8 — Your Linux Skills in Python

Here's a translation table of what you already know:

| Linux | Python |
|-------|--------|
| `ls` | `os.listdir()` |
| `cd` | `os.chdir()` |
| `pwd` | `os.getcwd()` |
| `cat file` | `open(file).read()` |
| `grep "text" file` | `"text" in line` |
| `head -5` | `lines[:5]` |
| `wc -l` | `len(lines)` |
| `cp a b` | `shutil.copy(a, b)` |
| `mv a b` | `shutil.move(a, b)` |
| `rm file` | `os.remove(file)` |
| `mkdir -p a/b` | `os.makedirs("a/b", exist_ok=True)` |
| `find . -name "*.py"` | `glob.glob("**/*.py")` |
| `\ | \` (pipe)` | Function composition |
| `$1` (argument) | `sys.argv[1]` |
| `for i in list` | `for i in list:` |
| `if [ -f file ]` | `os.path.isfile(file)` |
| `chmod +x` | `os.chmod(file, 0o755)` |

---

## Part 9 — Where to Go From Here

This course was Phase 1. Here's the roadmap ahead:

```
✅ Linux 101 (this course)
    ↓
📘 Python Basics (variables, loops, functions, reading/writing files)
    ↓
📗 Python for GIS (reading shapefiles, working with coordinates)
    ↓
📙 PyQGIS (automating QGIS, custom tools, batch processing)
    ↓
📊 Your own geospatial projects
```

**What you can already do today:**
- Navigate Linux confidently
- Work with files and folders from the terminal
- Search and filter text data
- Understand permissions and processes
- Write bash scripts to automate tasks
- Install and run QGIS
- Load data and make a map
- Write a basic Python script

**You started with "I don't know Linux."**
**You're ending with "I can use Linux for real work."**

---

## Final Project

Choose one:

1. **Data inventory script** — Write a bash or Python script that counts all files in a folder by type (.shp, .csv, .tif, .py) and prints a summary.

2. **Station search tool** — Write a script that takes a region name as argument and prints all stations in that region from `stations.csv`.

3. **Map automation** — In QGIS, load stations.csv, style it, add a base map, and export a PNG. Do it once manually, then write down the steps as a procedure.

4. **Your own idea** — What problem do you want to solve with Linux + GIS? Build a small prototype.

---

## Self-Test

1. How do you run a Python script from the terminal?
2. What Linux command is equivalent to Python's `os.listdir()`?
3. How do you read a file in Python?
4. What is PyQGIS?
5. Translate this Linux command to Python: `cat stations.csv | grep "CAR" | wc -l`

---

## Homework

1. Write a Python script that reads `stations.csv` and prints only stations above 500m elevation.
2. Write a Python script that uses `os.popen` to run `ls -la` and prints the output.
3. Write a bash script that calls a Python script — the bash script prepares data, the Python script processes it.
4. Install QGIS (if not already done) and explore the Python console (Plugins → Python Console). Type `print("Hello from PyQGIS")`.
5. **Final reflection:** Write down 5 things you learned in this course that you didn't know before.
