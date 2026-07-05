# Our Sample GIS Data — A Tour

All exercises in this course use files inside the `data/` folder.
This is what a real GIS project looks like on your computer.

```
data/
├── stations.csv          # Weather station locations (text)
├── rivers.txt            # River names and lengths (text)
├── landcover.txt         # Land cover types (text)
├── gps_tracks.txt        # GPS tracking points (text)
├── config.ini            # Project settings (text)
├── rainfall.csv          # Monthly rainfall data (text)
├── population.csv        # City population data (text)
├── shapefiles/           # Vector data (like QGIS layers)
│   ├── roads.shp         # Road network
│   ├── roads.shx
│   ├── roads.dbf
│   ├── roads.prj
│   ├── rivers.shp        # River lines
│   ├── landuse.shp       # Land use polygons
│   └── boundaries.shp    # Administrative boundaries
├── raster/               # Grid data (satellite images)
│   ├── elevation.tif
│   ├── satellite.tif
│   └── slope.tif
└── csv/                  # Spreadsheet data
    ├── wells.csv
    └── soil_samples.csv
```

## What You'll Learn With This Data

| Linux Skill | GIS Reason |
|-------------|------------|
| `cd` / `ls` | Navigate your project folders |
| `cp` / `mv` / `rm` | Organize shapefiles and rasters |
| `grep` | Search station names or filter data |
| `cat` / `less` | Inspect CSV files before loading into QGIS |
| `chmod` | Protect your data from accidental changes |
| `nano` | Edit QGIS project files and configs |
| Scripting | Automate batch processing of many files |

Everything you type in the terminal, you'll later do visually in QGIS.
The terminal is just faster and lets you repeat the same task on 100 files at once.
