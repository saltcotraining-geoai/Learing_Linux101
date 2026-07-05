# Recording Script — Video 1: Why Linux? (25 minutes)

**Tool:** Kazam (screen recorder)
**Style:** You + screen sharing. Slides first, then live demos.
**Tone:** Warm, conversational. Talk to one student, not a crowd.

---

## 0:00 — Intro (2 min)

**[Camera/you talking, no screen share yet]**

"Hello everyone, and welcome to Linux 101. I'm [Name], and I'll be your guide through this course.

If you're watching this on an old laptop that's slow. If you have no money for software licenses. If you've ever felt like technology is something that happens *to* you, not something you control — this course is for you.

By the end of this 12-week journey, you will:
- Install Linux on any computer, even one with 4GB of RAM
- Use the terminal like a pro
- Install QGIS (a free alternative to ArcGIS worth thousands)
- Write your own scripts
- And bridge into Python and GIS

But first — we need to answer one question: Why Linux? Why open source? Why do any of this matter to **you**?"

**[Transition to screen share]**

---

## 2:00 — What Is an Operating System? (4 min)

**[Show a simple diagram — draw it or show a slide]**

"Let's start simple. An operating system is the bridge between you and the computer hardware."

```
  YOU (the user)
       ↓
  Applications (browser, office, games)
       ↓
  OPERATING SYSTEM (Windows, macOS, Linux)
       ↓
  Hardware (CPU, RAM, hard drive, screen)
```

"The OS manages everything. Without it, your computer is just a box of wires.

There are three major operating systems families:
- **Windows** — costs money, closed source, made by Microsoft
- **macOS** — only runs on Apple hardware, closed source
- **Linux** — free, open source, runs on ANYTHING"

**[Show a slide with a comparison table]**

| OS | Cost | Can you modify it? | Who controls it? |
|----|------|-------------------|------------------|
| Windows | \$100+ | No | Microsoft |
| macOS | Only on Apple | No | Apple |
| Linux | **Free** | **Yes** | **Everyone** |

"Linux is the only one that costs nothing, runs on old hardware, and gives you complete control.

But what does 'open source' actually mean?"

---

## 6:00 — The Open Source Car Analogy (3 min)

**[You talking, maybe a simple visual]**

"Imagine a car.

With a **closed-source car** — the hood is welded shut. You can drive it, but you can't see the engine. If something breaks, only the manufacturer can fix it. You pay for every repair. If the company decides to stop supporting your model — too bad.

With an **open-source car** — the hood opens easily. You can see every part. You can modify it. You can take it to any mechanic. You can give a copy of the design to your friend. If the manufacturer disappears, you and your community keep the car running.

Linux is an open-source car. Windows and macOS are welded shut.

Open source means four essential freedoms:

1. **Use** the software for any purpose — zero cost
2. **Study** how it works — you can read the code
3. **Modify** it to do what YOU need
4. **Share** it with anyone — your friends, your classmates, your entire barangay"

---

## 9:00 — The Economic Argument (4 min)

**[Show a comparison slide — proprietary vs open source]**

"Let's get practical. What does a student actually need?"

**[Show a table — build it line by line as you talk]**

| What you need | Proprietary cost | Open source alternative | Cost |
|--------------|-----------------|----------------------|------|
| Operating system | Windows \$100 | Any Linux distro | **Free** |
| Office suite | Microsoft Office \$70/year | LibreOffice | **Free** |
| GIS software | ArcGIS \$100+/year | QGIS | **Free** |
| Image editing | Photoshop \$240/year | GIMP | **Free** |
| Programming | MATLAB \$900 | Python | **Free** |
| **Total** | **Over \$1,000/year** | **Everything** | **Free** |

"And here's the thing — open source doesn't expire. Your software doesn't stop working when your license runs out. No activation required. No upgrade pressure. It just works.

This matters especially in the Philippines — and I know many of you are watching from places where a \$100 software license is a month's worth of meals.

Open source is not just free. It's **freedom**."

---

## 13:00 — What Does Linux Look Like? (8 min — Distro Demo)

**[This is the visual centerpiece — record this live]**

"Now let me show you what Linux actually looks like. Because Linux is not ONE thing. It comes in different **distributions** — different flavors for different needs."

### [0:00 of this segment] — AntiX Demo

**[Boot from a USB or show a recording of AntiX booting]**

"This is **AntiX**. It runs on computers with just 256 megabytes of RAM. Yes — 256 MB. A laptop from 2008 runs this like new.

**[Show the desktop]**

Look — here's the menu, here's the file manager, here's the terminal, Firefox for browsing. It looks simple because it IS simple. No fancy animations. Just work.

AntiX is what I recommend for most beginners. It's based on Debian (one of the most stable Linux systems), it's lightweight, and it has everything you need to learn."

### [3:00 of this segment] — Puppy Linux Demo

**[Show Puppy Linux]**

"This is **Puppy Linux**. The entire operating system runs in RAM. You boot from a USB, it loads into memory, and everything is instant. The ISO file is only 300 megabytes. You can fit it on a CD.

Puppy Linux is perfect for laptops with 1-2GB of RAM. It feels faster than any computer has a right to feel."

### [5:00 of this segment] — Lubuntu/Xubuntu Demo

**[Show Lubuntu]**

"This is **Lubuntu**. If your laptop is from 2015 or newer with at least 4GB of RAM, this gives you a more modern, Windows-like experience.

**[Show start menu, settings, file manager]**

It comes with LibreOffice, Firefox, and everything you need for daily work."

### [7:00 of this segment] — Where to Find Them

**[Show download pages — pre-loaded screenshots if offline]**

"Here's where you download each one:

- **AntiX:** antixlinux.com → Download
- **Puppy Linux:** puppylinux.com
- **Lubuntu:** lubuntu.net

Write these down. In our next video, I'll show you exactly how to put them on a USB stick and boot them."

---

## 21:00 — The Bridge to QGIS and Python (2 min)

**[You talking]**

"So why am I — someone who teaches GIS — making a Linux course?

Because the tools we use in GIS — QGIS, Python, PostGIS, GDAL — all run best on Linux. And they're all open source.

The path we're on:

```
Linux (this course) — you are here
    ↓
Terminal & Scripting (weeks 6-10)
    ↓
QGIS — open source GIS (week 11)
    ↓
Python + PyQGIS (week 12)
    ↓
Your own projects — maps, analysis, automation
```

But even if you never touch GIS — the Linux skills you learn here will make you a better computer user. Period."

---

## 23:00 — Outro (2 min)

**[You talking, warm and encouraging]**

"Here's what I want you to do before the next video:

1. **Think** — What software do you use every day? How much does it cost? Is it open source?
2. **Write down** — One thing you want to accomplish with this course.
3. **Share** — Tell a friend about open source. The more people who know, the stronger our community.

In the next video, I'll show you:
- How to choose the right distro for YOUR laptop
- How to create a bootable USB step by step
- How to boot Linux for the very first time

No prior experience needed. Just a USB stick and curiosity.

Linux is not just free software. It's a community of people who believe that technology should be accessible to everyone — regardless of their resources.

And now you're part of it.

Thank you for watching. See you in Video 2."

**[Fade out or end screen with course playlist link]**

---

## Production Notes for This Video

| Segment | Time | Screen | Audio |
|---------|------|--------|-------|
| Intro | 0-2 min | Camera / your face | Warm greeting |
| What is an OS? | 2-6 min | Slides (diagram + table) | Explanatory |
| Open source car analogy | 6-9 min | Camera / simple text | Conversational |
| Economic argument | 9-13 min | Comparison table build-up | Passionate |
| Distro demos | 13-21 min | **Record LIVE** boot screens | Show, don't just tell |
| Bridge to GIS | 21-23 min | Path diagram slide | Forward-looking |
| Outro | 23-25 min | Camera / your face | Warm, encouraging |

**Prep checklist before recording:**
- [ ] Prepare slides or images for the OS diagram and comparison table
- [ ] Kazam open and tested (record a 30-second test first)
- [ ] USB with AntiX ready to demo (or pre-record the boot if risky)
- [ ] Screenshots of distro download pages (in case no internet during recording)
- [ ] Write your name and the course title on a paper behind the camera
- [ ] Smile. You're giving someone a gift — the gift of free knowledge.
