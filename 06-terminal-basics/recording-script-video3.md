# Recording Script — Video 3: Peek at the Future (Terminal → Python → QGIS)

**Duration:** ~25 minutes  
**Style:** Live screen recording. Terminal work first, then Python, then QGIS — all using the same data file.  
**Goal:** Students practice typing commands, then see their data magically appear in Python and on a QGIS map.

---

## 0:00 — Intro: "Today We Peek at the Future" (2 min)

**[Camera, no screen share]**

"Welcome back to Linux 101.

So far, you've learned to navigate your desktop and open the terminal. You've created folders. You've typed `pwd`, `ls`, and `cd`.

Today, we change gears. I want to show you **where all of this is heading**.

By the end of this video, you will:
- Open the terminal and navigate to your data folder — **you** type this time
- Use `cat` and `grep` to look inside a file
- Write a **Python script** that reads the same file
- Load the same data into **QGIS** and see it as points on a real map

Three tools. One data file. By the end, you'll see why every command we learn matters."

---

## 2:00 — Terminal Warmup: Navigate to Your Data (8 min)

**[Screen share — terminal open, font large]**

"Open your terminal. Type along with me."

### Step 1: Find Yourself

```bash
pwd
```

"Mine says `/home/student`. Yours should look similar."

### Step 2: Navigate to the Course Data

```bash
cd ~/Desktop/Learning_Linux101/data
```

If that path doesn't exist on your machine:

```bash
cd ~/Learning_Linux101/data
```

Or wherever you saved the course files.

```bash
pwd
ls
```

"You should see files like `stations.csv`, `rivers.txt`, and folders like `shapefiles/` and `raster/`."

**[Wait for students — or say "Pause the video if you need to catch up"]**

### Step 3: Look Inside a File

```bash
cat stations.csv
```

"There's our data — weather station names, coordinates, elevation, and region."

**[Let it scroll]**

"Now let's search for something specific:"

```bash
grep "CAR" stations.csv
```

"Two stations in the Cordillera Administrative Region. Good."

```bash
grep "Baguio" stations.csv
```

"There's Baguio — 1,500 meters elevation."

### Step 4: Count Things

```bash
wc -l stations.csv
```

"11 lines — 1 header row plus 10 stations."

### Step 5: Create a Working Folder

```bash
cd ~
mkdir -p peek-future
cd peek-future
pwd
```

"Now copy our data file here so we don't modify the original:"

```bash
cp ~/Desktop/Learning_Linux101/data/stations.csv .
ls
```

"Good. We have `stations.csv` ready to use."

> **For viewers:** "Pause and make sure you're in the `peek-future` folder with `stations.csv` inside. Type `pwd` and `ls` to confirm."

**[This section is pure typing practice — they're unconsciously building speed]**

---

## 10:00 — Python Peek: Read the Same File (8 min)

**[Terminal still open, same folder]**

"Now let's do something that looks like magic. We're going to write a tiny Python program that reads this CSV file.

Don't worry if you've never seen Python. Just watch what happens."

### Step 1: Open nano

```bash
nano read-stations.py
```

"Nano opens. Type this — carefully — line by line:"

```python
#!/usr/bin/python3
with open("stations.csv") as f:
    for line in f:
        print(line.strip())
```

"That's six lines. Let me explain each one:
- Line 1: This is a Python script
- Line 2: Open the file
- Line 3: For each line in the file...
- Line 4: Print it (removing the extra blank line)"

**[Type it slowly on screen]**

"Save with Ctrl+O, Enter. Exit with Ctrl+X."

### Step 2: Run It

```bash
python3 read-stations.py
```

**[Output scrolls — same as `cat stations.csv`]**

"It printed the same thing as `cat`! That's because Python read the same file and printed every line."

### Step 3: Make It Search (Like grep)

```bash
nano read-stations.py
```

**[Change the file — use arrow keys to edit]**

Change to:

```python
#!/usr/bin/python3
with open("stations.csv") as f:
    for line in f:
        if "CAR" in line:
            print(line.strip())
```

"Save, exit, run:"

```bash
python3 read-stations.py
```

**[Output: only CAR stations]**

"It's like `grep "CAR" stations.csv` — but in Python! Two lines of code doing the same thing."

### Step 4: Make It Do Something Grep Can't

```bash
nano read-stations.py
```

Change to:

```python
#!/usr/bin/python3
with open("stations.csv") as f:
    next(f)  # skip header
    for line in f:
        parts = line.strip().split(",")
        name = parts[0]
        elev = int(parts[3])
        if elev > 500:
            print(f"{name} is at {elev}m elevation")
```

**[Run it]**

```bash
python3 read-stations.py
```

Output:
```
Baguio is at 1500m elevation
Banaue is at 1200m elevation
Tagaytay is at 640m elevation
```

**[Pause for effect]**

"We just found all high-elevation stations and printed a sentence for each one. Try doing THAT with grep alone.

In a few weeks, you'll write scripts like this from scratch. Today, you just ran one."

> **For viewers:** "Don't worry if you can't type all of this perfectly. Just watch and understand the idea. We'll learn Python properly later in the course."

---

## 18:00 — QGIS Peek: See the Data on a Map (5 min)

**[Open QGIS — either already running or launch it]**

"Now for the grand finale. We'll load the same `stations.csv` into QGIS and see it as points on a real map."

### Step 1: Open QGIS

```bash
qgis
```

"Or find QGIS in your menu."

### Step 2: Load the CSV

"Click **Layer** → **Add Layer** → **Add Delimited Text Layer**."

**[Navigate through the dialog slowly]**

"Browse to the file. Select `stations.csv`."

"Set:
- X field: `lon`
- Y field: `lat`
- Geometry CRS: `EPSG:4326`"

"Click **Add**, then **Close**."

### Step 3: See the Map

**[Points appear on the world map. Zoom to the Philippines]**

"There are our stations. Baguio. Manila. Davao. Every station from the CSV file — now visible on a real map."

### Step 4: Add a Base Map

"In the Browser panel, double-click **XYZ Tiles** → **OpenStreetMap**."

**[Drag it below the stations layer]"

"Now our stations sit on top of a real map of the world. This is GIS."

### The Connection

**[Stand back from the screen — camera or just your voice]**

"Look at what we did in 25 minutes:

1. **Terminal:** We navigated to the file, looked inside, searched it
2. **Python:** We read the same file and wrote a custom search
3. **QGIS:** We loaded the same file and saw it as points on a map

**Same data. Three tools. All free. All open source. All running on Linux.**

This is why we're learning the terminal. Because the terminal connects everything."

---

## 23:00 — Outro: "This Is Why" (2 min)

**[Camera]**

"Here's the honest truth: you probably didn't understand every line of that Python script. And that's completely fine.

What matters is that you **saw the connection**:

- Files on your computer contain data
- The terminal lets you explore that data
- Python lets you process that data
- QGIS lets you visualize that data

In the next several videos, we'll go back to the terminal and learn it properly:
- Video 4: More file operations — copy, move, rename, delete
- Video 5: Searching with grep and pipes
- Video 6: Permissions and processes
- Video 7: Scripting for real

And by the end, you'll write that Python script yourself — without looking at my code.

**Before the next video:**

1. Open the terminal and navigate to your data folder 3 times — get faster each time
2. Type `cat stations.csv` and `grep "your-region" stations.csv`
3. Try changing the Python script — change `"CAR"` to `"Visayas"` and run it again

You're doing great. The hardest part — opening the terminal — is behind you.

See you in Video 4."

**[Fade out]**

---

## Production Notes

| Time | Segment | Screen | Typing by student? |
|------|---------|--------|-------------------|
| 0-2 | Intro | Camera | No |
| 2-10 | Terminal warmup | Terminal | **Yes — type along** |
| 10-18 | Python peek | Terminal + nano | **Yes — type along** |
| 18-23 | QGIS peek | QGIS window | Watch only |
| 23-25 | Outro | Camera | No |

**Key difference from earlier videos:** This one is **interactive**. Tell students repeatedly to pause and type along. The value is in their fingers moving, not in watching you.

**Prep checklist:**
- [ ] `stations.csv` in the course data folder
- [ ] `read-stations.py` written ahead (but type it live for authenticity)
- [ ] QGIS installed and working (test loading the CSV beforehand)
- [ ] Terminal font LARGE enough for viewers to read code
- [ ] Nano open with the Python code visible — type slowly
- [ ] Know the keyboard shortcut to switch between terminal and QGIS (Alt+Tab)
- [ ] Practice the Python parts — a typo on camera is fine (shows it's real) but recovery should be smooth

**The Python script:** Keep it simple. Three different versions:
1. Just print all lines (like `cat`)
2. Filter by region (like `grep`)
3. Parse CSV and print formatted (beyond grep — the "aha")
