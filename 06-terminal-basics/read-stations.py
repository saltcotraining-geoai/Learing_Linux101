#!/usr/bin/python3
"""Read stations.csv and print high-elevation stations."""
with open("stations.csv") as f:
    next(f)  # skip header
    for line in f:
        parts = line.strip().split(",")
        name = parts[0]
        elev = int(parts[3])
        region = parts[4]
        if elev > 500:
            print(f"{name} ({region}): {elev}m elevation")
