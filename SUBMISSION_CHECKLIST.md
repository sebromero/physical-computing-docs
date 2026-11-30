# Submission Checklist

Go through this list before you hand in. Delete this file from your final repo (or keep it – your choice).

## Repository
- [ ] Repo is **public** (or the lecturer has been invited) and has a descriptive name
- [ ] GitHub "About" box filled in: one-line description + topics (e.g. `arduino`, `micropython`, `physical-computing`)
- [ ] No passwords / WiFi credentials committed (`secrets.py` is in `.gitignore`)
- [ ] No junk files (`.DS_Store`, `__pycache__`, …)

## README – Understanding the project
- [ ] Hero image or GIF of the finished project at the top
- [ ] Demo video showing the project **in use**, viewable by anyone (no school OneDrive/SharePoint links)
- [ ] **Concept** explains the idea, inspiration and target audience
- [ ] **How to Play / How it Works** – step by step, from switching on to reset
- [ ] **Key Interactions** table: every input → component → output
- [ ] GIFs of the key interactions
- [ ] State diagram or flow chart of the program
- [ ] "How it works" explains the role of each key component

## README – Replicating the project
- [ ] Complete bill of materials with exact models (also in `hardware/BOM.csv`)
- [ ] Software + library list with versions and sources
- [ ] Wiring diagram (image) **and** its source file in `hardware/wiring/`
- [ ] Pin table
- [ ] Assembly steps with photos
- [ ] Upload / installation instructions that actually work on a fresh board
- [ ] Configurable settings documented

## 3D printing / fabrication (if applicable)
- [ ] Printable files (`.stl` / `.3mf`) in `3d-models/stl/`
- [ ] Editable source files or a link to them in `3d-models/source/`
- [ ] The `.stl` files are actually uploaded, not just mentioned
- [ ] Print settings table (material, layer height, infill, supports)
- [ ] Credits for any downloaded models (with license)

## Code
- [ ] All code in `src/` (one subfolder per board if you have several), runs as-is after following the README
- [ ] Full code is **linked**, not pasted into the README
- [ ] Code is commented; pins and constants are named, not magic numbers
- [ ] Third-party libraries credited

## Final test
- [ ] A classmate read the README and confirmed they could rebuild it
- [ ] All images and links in the README work (check on github.com, not just locally!)
- [ ] All template placeholders `[ … ]` and instruction comments removed
