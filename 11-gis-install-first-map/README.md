# Week 11 — Bridge to GIS: Installing QGIS and Making Your First Map

**Goal:** Install QGIS on your Linux system and create a simple map using the data files we've been practicing with.

---

## Part 1 — What Is QGIS?

**QGIS** (Quantum GIS) is a free, open-source Geographic Information System. It lets you:
- View maps and satellite imagery
- Create and edit geographic data
- Analyze spatial patterns
- Make beautiful maps for reports

**Why QGIS on Linux?**
- It's free (no \$100+ ArcGIS license needed)
- It's open source (like Linux itself)
- It runs on any Linux distro
- You can automate it with Python (PyQGIS)

---

## Part 2 — Installing QGIS

**Method 1: From the terminal (if you have internet or a package cache)**

```bash
sudo apt update
sudo apt install qgis
```

This installs QGIS and all its dependencies. It may take 5-10 minutes.

**Method 2: AppImage (works offline, no install needed)**

Download the QGIS AppImage from a USB your instructor provides:

```bash
# Copy the AppImage to your home folder
cp /media/usb/QGIS-*.AppImage ~/qgis

# Make it executable
chmod +x ~/qgis/QGIS-*.AppImage

# Run it
./qgis/QGIS-*.AppImage
```

**Method 3: From Synaptic (GUI)**

1. Menu → System → Synaptic Package Manager
2. Search for "qgis"
3. Right-click → Mark for Installation
4. Click "Apply"

> **Note:** If you don't have internet, your instructor will provide a USB with QGIS and all needed packages. Use Method 2 (AppImage) for the simplest offline setup.

---

## Part 3 — Your First QGIS Launch

After installation, start QGIS:

```
Menu → Education → QGIS Desktop
```

Or terminal:

```bash
qgis
```

When QGIS opens, you'll see:

```
┌──────────────────────────────────────────────────────────────┐
│ [Project] [Edit] [View] [Layer] [Plugin] [Processing] [Help]  │
├─────────────┬────────────────────────────────────────────────┤
│  Browser    │          Map Canvas                            │
│  Panel      │                                                │
│             │                                                │
│  Layers     │                                                │
│  Panel      │                                                │
│             │                                                │
│             │                                                │
├─────────────┴────────────────────────────────────────────────┤
│  Coordinate:  [x: 0.0, y: 0.0]    Scale: [1:10000000]       │
└──────────────────────────────────────────────────────────────┘
```

Don't worry about the details. We'll just add data and make a simple map.

---

## Part 4 — Loading Our CSV Data (Stations)

1. Click **Layer** → **Add Layer** → **Add Delimited Text Layer**
2. Browse to `Learning_Linux101/data/stations.csv`
3. Make sure:
   - File format: CSV
   - X field: `lon`
   - Y field: `lat`
   - Geometry CRS: `EPSG:4326` (WGS 84 — standard GPS coordinates)
4. Click **Add**
5. Click **Close**

You should see points appear on the world map! Each point is a weather station.

**Congratulations — you just made your first GIS map.**

---

## Part 5 — Loading Shapefile Data

Remember the `.shp` files in our data folder? Let's load them:

1. Click **Layer** → **Add Layer** → **Add Vector Layer**
2. Source type: File
3. Browse to `Learning_Linux101/data/shapefiles/roads.shp`
4. Click **Add**

You'll see road lines appear on the map. Add `rivers.shp` the same way.

---

## Part 6 — Making the Map Look Nice

Let's style the layers:

**Change station colors:**
1. Right-click the stations layer → **Properties**
2. Click **Symbology** (the paintbrush icon)
3. Change the color from yellow to red
4. Change the size from 2 to 4
5. Click **OK**

**Change river colors:**
1. Right-click rivers → **Properties** → **Symbology**
2. Change the color to blue
3. Change the stroke width to 2
4. Click **OK**

---

## Part 7 — Adding a Base Map

QGIS can show satellite imagery or street maps as a background:

1. Double-click on **XYZ Tiles** in the Browser panel
2. Choose **OpenStreetMap** or **Google Satellite**
3. Drag it to the bottom of the Layers list

Now your station points appear on top of a real map!

---

## Part 8 — What the Terminal Has to Do With This

Everything you learned in the terminal connects to QGIS:

| Terminal | QGIS Equivalent |
|----------|----------------|
| `ls` files in data folder | Browser panel / Add Layer |
| `cp` shapefiles to project folder | Save project, copy data |
| `grep "Baguio" stations.csv` | Select features by expression |
| `nano config.ini` | Project Properties → Settings |
| `chmod` protect data files | Read-only layers in QGIS |
| `ps aux \| grep qgis` | Check if QGIS is running |
| `cat stations.csv \| head -5` | Open attribute table → first rows |

You already know the concepts. QGIS just gives them a visual interface.

---

## Part 9 — Your First Map Export

1. **Project** → **New Print Layout**
2. Give it a name (e.g., "My First Map")
3. Click **Add Item** → **Add Map**
4. Draw a rectangle on the page — your map appears inside it
5. Click **Add Item** → **Add Legend** — shows what each symbol means
6. Click **Add Item** → **Add Label** — type a title like "Weather Stations"
7. **Layout** → **Export as Image** → Save as PNG

You now have a map to share.

---

## Self-Test

1. What does QGIS stand for?
2. How do you load a CSV file as a map layer?
3. How do you change the color of a layer?
4. What CRS do GPS coordinates typically use?
5. How do you add a base map (satellite imagery)?
6. How do you export your map as an image?

---

## Homework

1. If QGIS is installed, load `stations.csv` and `rivers.txt` as layers. Style them.
2. Add an OpenStreetMap base map.
3. Navigate to your home town or a place you know. Zoom in.
4. Create a print layout with your map, legend, and a title.
5. Export the map as a PNG image.
6. **Reflect:** How does knowing the terminal (grep, pipes, filesystem) help you understand what QGIS is doing behind the scenes?
