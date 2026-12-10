<p align="center">
  <a href="https://davidgao520.github.io/Picsis/"><img src="assets/banner.svg" alt="Picsis: your whole medicine cabinet, zipped up" width="100%"></a>
</p>

<h3 align="center">
  <a href="https://davidgao520.github.io/Picsis/">▶ Open the live site</a>
</h3>

<p align="center">
  <img alt="Status: concept" src="https://img.shields.io/badge/status-concept-e6c453?style=for-the-badge&labelColor=232c1c">
  <img alt="three.js r128" src="https://img.shields.io/badge/three.js-r128-8fa878?style=for-the-badge&labelColor=232c1c">
  <img alt="Build step: none" src="https://img.shields.io/badge/build_step-none-f3b7c4?style=for-the-badge&labelColor=232c1c">
  <img alt="Vanilla JS" src="https://img.shields.io/badge/vanilla-JS-f0b72f?style=for-the-badge&labelColor=232c1c">
  <img alt="Made at UW" src="https://img.shields.io/badge/made_at-UW-9fb2e6?style=for-the-badge&labelColor=232c1c">
</p>

<p align="center">
  <a href="#-what-is-picsis">What it is</a> ·
  <a href="#-the-scroll-story">Scroll story</a> ·
  <a href="#-things-to-try">Things to try</a> ·
  <a href="#-five-looks">Five looks</a> ·
  <a href="#-how-it-is-built">How it is built</a> ·
  <a href="#-run-it-locally">Run it</a> ·
  <a href="#-team">Team</a>
</p>

---

## ✨ What is Picsis?

Most students carry no medicine. Then a headache hits in the middle of a lecture, and the only pill around is a loose one at the bottom of a bag, with no label.

**Picsis is our answer.**

| | |
|:--:|:--|
| 🧳 | A **slim soft zip case** that opens flat like a book |
| 🔖 | **Ten labeled pouches** on a center rail, from Pain to Sleep |
| 💊 | **Sealed single-dose packets**, each with its original label, so the name, the dose and the expiry date stay in view |
| 🔁 | When a pouch runs out, **slide it off the rail** and slide a fresh one on |
| 🎓 | Made for **first-year students**, starting at the University of Washington |

> **Picsis is a student venture.** It is a concept and is not for sale yet.

This repo holds the Picsis website: one page where you can unzip the case yourself.

## 🎬 The scroll story

The first screen holds a live 3D model of the case. Scrolling plays the product demo.

| # | Step | What you see |
|:-:|:--|:--|
| 1 | **Unzip it.** | The gold pull runs all the way around the case |
| 2 | **It lies flat, like a book.** | The lid swings open and the pouches fan out like pages |
| 3 | **Ten pouches, ten labels.** | One pouch turns upright and slides off the rail toward you |
| 4 | **Empty? Swap it.** | The empty pouch flies off and a fresh one slides on |
| 5 | **Pick your look.** | The case zips up, spins, and wears the fabric you choose |

## 🎮 Things to try

The page reacts to almost everything you do.

| Do this | And this happens |
|:--|:--|
| 🖱 **Scroll** | The case unzips, opens, and closes again |
| ✋ **Drag the case** | It turns |
| 👆 **Click a pouch** while the case is open | It slides off the rail. Click it again to put it back |
| 📦 **Click the closed case** | The page jumps to the open view |
| ⌨ **← and → keys**, or the five dots | Jump from step to step. Handy when you present |
| 🎨 **Pick a fabric swatch** | The 3D case and the whole page change color |
| 💊 **Tap a packet card** | You use that packet. "Slide in a refill" fills the pouch again |
| 🌟 **Move the mouse** | A soft glow and floating particles follow you, and the case leans your way |
| 💥 **Click anywhere** | Sparks |
| 🤐 **Drag the zipper** on the right edge | It scrolls the page |

## 🎨 Five looks

<p align="center">
  <img src="assets/looks.svg" alt="Sage Seersucker, Blush Quilted, Navy Pinstripe, Terracotta Speckle and Sunny Gingham" width="100%">
</p>

| Look | Fabric | The page turns |
|:--|:--|:--|
| **Sage Seersucker** | Sage stripes on cream, gold zipper pull | Deep sage |
| **Blush Quilted** | Quilted pink diamonds, rose-gold pull | Berry |
| **Navy Pinstripe** | Thin stripes on navy, silver pull | Midnight blue |
| **Terracotta Speckle** | Speckled clay, cream pull | Burnt clay |
| **Sunny Gingham** | Yellow gingham, gold pull | Golden olive |

These are concept designs. Final fabrics may change.

## 🧵 How it is built

- **One file.** Everything lives in `index.html`. No framework, no bundler, no build step.
- **The 3D case** is drawn with [three.js](https://threejs.org/) r128. It is our team's product design, rebuilt for the web: two fabric trays with a hinge, a zipper tape with a gold pull, a center rail, ten clear pouches with colored tabs, and the packets inside them.
- **One number runs the show.** Scrolling sets a single "open" value. The first 40% moves the zipper, the next 40% opens the lid, and the last 20% fans the pouches.
- **One fabric, two places.** A small canvas paints each fabric. The same canvas covers the 3D case and the striped band further down the page, so they always match.
- **Particles and sparks** are a plain 2D canvas. Everything else is CSS.
- **It degrades kindly.** If WebGL or the 3D library cannot load, the page shows a drawing of the open case instead. It also respects the "reduce motion" setting.

More detail is in [`docs/DESIGN.md`](docs/DESIGN.md).

## 🚀 Run it locally

```bash
git clone https://github.com/DavidGao520/Picsis.git
cd Picsis
python3 -m http.server 8000
```

Then open <http://localhost:8000>. Opening `index.html` directly in a browser works too.

## 🌍 Deploy

The live site is at **<https://davidgao520.github.io/Picsis/>**. GitHub Pages serves it from the `main` branch, so every push updates it.

It is a static site, so any static host works.

- **GitHub Pages:** Settings → Pages → Deploy from a branch → `main`, `/ (root)`.
- **Vercel:** import this repo, keep the defaults (no framework, no build command), and deploy.

## 📊 The research behind it

The numbers on the site come from our own small studies of UW students.

| What we found | Where it comes from |
|:--|:--|
| **13 of 16** had needed medicine or first aid away from home in the last three months | October survey, n = 16 |
| **10 of 16** carry no medicine on a normal school day | October survey, n = 16 |
| **5 of 16** had been unsure what a loose pill was or whether it had expired | October survey, n = 16 |
| **9 of 11** women had needed over-the-counter medicine during class | December poll, 11 women of 20 students |

These are small samples. Read them as early signals, not as proof.

## 📁 What is in this repo

```
index.html          the whole site
404.html            a small "not found" page
assets/             logo, README banner, looks strip
docs/DESIGN.md      design notes: colors, type, motion, the 3D model
tools/make_art.py   builds the README artwork
CHANGELOG.md        what changed in each version
```

## 🧭 What is next

Ideas, not promises:

- Save waitlist sign-ups. Today the form is a preview and stores nothing.
- Settle the final fabrics and the final list of what goes in each pouch.
- Add product photos once we have a sample in hand.

## 👥 Team

| | Role |
|:--|:--|
| **David** | Research |
| **Taka** | Sales and marketing |
| **Allison** | Business model and risk |
| **Pranavi** | Financials and funding |

Picsis started in ENTRE 370 at the UW Foster School of Business, Fall 2026.

## 📌 Good to know

Picsis carries over-the-counter medicine in its makers' sealed packets. Always read and follow each label. Picsis does not replace advice from a doctor or pharmacist. In an emergency, call 911.
