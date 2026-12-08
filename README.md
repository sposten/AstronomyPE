# AstronomyPE — The "Pro Enough" Guide to Astronomy & Astrophotography

A friendly, practical, zero-gatekeeping introduction to visual astronomy, DSLR/mirrorless astrophotography, and modern smart telescopes—from your first naked-eye night to stacking and processing real deep-sky data with free tools.

## Files in This Repository

- **[`pro-enough-astronomy-astrophotography-guide.md`](pro-enough-astronomy-astrophotography-guide.md)** — Full Markdown source (with MathJax formulas, custom SVG figures, Mermaid diagrams, tables, and field exercises).
- **[`pro-enough-astronomy-astrophotography-guide.html`](pro-enough-astronomy-astrophotography-guide.html)** — Standalone, offline, print-ready HTML handout (all figures and equations embedded).
- **[`pro-enough-astronomy-astrophotography-guide.pdf`](pro-enough-astronomy-astrophotography-guide.pdf)** — Ready-to-share PDF version.
- **[`figures/`](figures/)** — 9 custom SVG figures and [`figures/make_figures.py`](figures/make_figures.py) generator script.

## What's Inside

1. **Part 1: Reading the Sky & Observing Safely** — 90-second history (Galileo & Messier to CMOS sensors and smart scopes), strict ISO 12312-2 solar observing safety, red-light etiquette, celestial coordinates (Alt-Az vs. RA/Dec), Bortle Dark-Sky Scale (Classes 1–9), transparency vs. seeing, Moon planning, binoculars & averted vision, and your starter field kit + Stellarium setup.
2. **Part 2: Telescopes, Mounts & Optics Without the Jargon** — Aperture, focal length, focal ratio, and why magnification is a trap (apparent sky sizes to scale), optical designs side by side (refractors, Dobsonians, SCTs/Maksutovs, smart telescopes), eyepieces & exit pupil, Alt-Az vs. Equatorial & Harmonic mounts, plate solving, and dodging department-store "hobby killers."
3. **Part 3: Astrophotography With Cameras (Tripod to Star Tracker)** — Wide-field Milky Way nightscapes (RAW, manual focus, Bahtinov masks, 500 Rule vs. NPF Rule), lunar & planetary lucky imaging (Looney 11, Barlow sampling, AutoStakkert!4 & WaveSharp), compact star trackers, calibration frames (Lights, Darks, Flats, Bias), stacking SNR math ($\text{SNR} \propto \sqrt{N}$), and linear histograms vs. Generalized Hyperbolic Stretch (GHS).
4. **Part 4: Smart Telescopes — The Modern Backyard Observatory** — How smart telescopes work under the hood, an honest 2026 comparison (ZWO Seestar S30/S50 series, Dwarflab Dwarf 3, Vaonis Vespera II/Pro, Celestron Origin, Unistellar Odyssey), getting 3× better results (EQ wedge mode, mosaic framing, raw FITS saving), exporting FITS into desktop software, and smart scope vs. traditional modular rig trade-offs.
5. **Part 5: Hands-On Project — Two Nights Under Real Skies** — A 6-section end-to-end walkthrough capturing and processing the Andromeda Galaxy (M31) or Orion Nebula (M42) via *both* a camera rig and a smart telescope—from Stellarium planning to stacking in **Siril 1.4+**, AI gradient removal & denoising in **GraXpert**, SPCC, **GHS** stretching, **StarNet++** starless separation, and final quality audit.
6. **Part 6: Real-World Astronomy & Troubleshooting** — The 2026 free astro software map (plus when PixInsight makes sense), visual sketching & double stars, citizen science (AAVSO, Unistellar/SETI, Zooniverse), star parties & outreach, data management, and a complete star-shape & image troubleshooting playbook.
7. **Appendix A:** The "Pro Enough" Astronomy & Astrophotography Cheat Sheet (Bortle quick guide, seasonal top-20 beginner targets, exposure/NPF/planetary reference, calibration recipe card, Siril/GraXpert processing checklist, and optics formulas).
8. **Appendix B:** Complete A–Z Glossary of astronomy, optics, mount, sensor, and processing terms.
9. **Appendix C:** Where to Learn More (classic books, YouTube teachers, free software hubs, and communities).

## Build

To regenerate the SVG figures and rebuild the standalone HTML and PDF locally:

```bash
MPLCONFIGDIR=/tmp/mpl uv run --no-project --with matplotlib --with numpy python figures/make_figures.py
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-astronomy-astrophotography-guide.md
```

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-astronomy-astrophotography-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes, star parties, and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
