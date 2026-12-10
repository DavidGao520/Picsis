# Picsis website: design notes

Short notes on why the site looks and moves the way it does. Everything described here lives in `index.html`.

## The idea

**The site is the case.** A zipper opens the page. Scrolling unzips the real 3D model. Picking a fabric re-upholsters every section. A visitor should leave knowing three things: it zips, it lies flat, and every pouch has a label.

## Color

The default stage is deep sage with cream text and a gold accent, taken from the Picsis logo (green `#606e4a` on cream `#f9f4e6`).

Each look brings its own fabric and its own stage. Picking one changes the CSS variables for the whole page and repaints the 3D case.

| Look | Fabric base | Fabric accent | Zipper | Pull | Stage (dark to light) | Glow | Pop |
|:--|:--|:--|:--|:--|:--|:--|:--|
| Sage Seersucker | `#f3f2e8` | `#8fa878` | `#7f9a6b` | `#d4af37` | `#232c1c` to `#5e714b` | `#a9c191` | `#e6c453` |
| Blush Quilted | `#f6d3d9` | `#e39aab` | `#f0b8c2` | `#d9a08c` | `#35141f` to `#98495f` | `#f3b7c4` | `#f3c9ae` |
| Navy Pinstripe | `#1f2a44` | `#8fa0c8` | `#2c3a5a` | `#c0c6cf` | `#0c1226` to `#3b4d85` | `#9fb2e6` | `#dfe5f0` |
| Terracotta Speckle | `#c9714f` | `#f0c3a8` | `#a9573a` | `#e8d9b5` | `#2c130a` to `#87432b` | `#f0b08c` | `#f2e3be` |
| Sunny Gingham | `#fbf3d0` | `#f0b72f` | `#e0b030` | `#d4af37` | `#2b2107` to `#876711` | `#f6d36b` | `#ffe48a` |

The ten pouch tabs use one of four palettes (bright, pastel, navy, earth) so they stay readable on each fabric. Tab text flips between dark and white based on the tab's brightness.

## Type

- **Instrument Serif** for headlines and numbers. It gives the page a calm, editorial voice.
- **Manrope** for everything else. It stays clear at small sizes.

Copy is written in short, plain sentences.

## The scroll story

The first section is 5.6 screens tall, and the 3D view is pinned inside it. Scroll progress `p` runs from 0 to 1.

| Scroll | Step | What moves |
|:--|:--|:--|
| 0 to 0.12 | Hero | The closed case floats and sways |
| 0.13 to 0.27 | Unzip it. | The gold pull runs around the case |
| 0.30 to 0.41 | It lies flat, like a book. | The lid swings open, then the pouches fan out |
| 0.50 to 0.66 | Ten pouches, ten labels. | The Fever pouch turns upright, slides up, and comes toward the camera |
| 0.66 to 0.75 | Empty? Swap it. | That pouch flies off. A fresh one appears and slides down the rail |
| 0.83 to 0.95 | Pick your look. | The case closes, then spins slowly |

One value, `open`, drives the model: 0 to 0.4 moves the zipper, 0.4 to 0.8 opens the lid, 0.8 to 1 fans the pouches. The camera moves between a few hand-set positions and eases between them.

Motion is time-based, not scroll-locked, where that reads better. If someone jumps straight past the swap, the swap still plays.

## The 3D case

The model is the team's product design, rebuilt part by part in three.js r128.

- Two fabric trays joined by a hinge. Closed, the case is about three times as long as it is thick, so it reads as a slim pouch.
- A zipper tape around the seam, and a gold pull with a tab that turns to follow the zipper.
- A rail down the center of each tray. Five clear pouches hang on each rail.
- Each pouch has a colored spine, a labeled tab, and two or three packets with printed labels.
- A logo patch on the lid.

The fabric is painted on a small canvas. That canvas is the texture for the case and also the striped band in the "Why" section, so the two always match.

## Interaction

| Input | Response |
|:--|:--|
| Scroll | Plays the story |
| Drag on the case | Turns it |
| Click a pouch | Slides it off the rail, or back on |
| Click the closed case | Jumps to the open view |
| Arrow keys, dots | Step through the story |
| Swatches | Change the look everywhere |
| Pointer move | Glow, particles, a small lean of the case, tilt on cards |
| Click | Spark burst |

## Care for every visitor

- **No WebGL?** The page shows a drawing of the open case and hides hints that only make sense in 3D.
- **Reduced motion** turns off the intro, the float, the spin, and the sparks.
- **Touch screens** skip the cursor effects.
- **Small screens** stack the story: the case sits above the text.
- **The waitlist form is a preview.** It tells people that sign-ups are not saved yet.

## Performance

- One animation loop for the whole page.
- Pixel ratio is capped at 2.
- The 3D library loads after the page, from a CDN, with a second CDN as backup.
