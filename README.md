# Biophysical Modelling of Gas Bubble Dynamics

📄 **[Read the full document (PDF)](gas-bubble-dynamics.pdf)**

**Radial and translational analysis of a gas bubble in an idealised liquid, motivated by gas microemboli in the bloodstream.**

The work develops two complementary models of a gas bubble in a liquid.

## Contents

- **Radial dynamics**: the Rayleigh–Plesset equation, which relates the acceleration of the bubble interface to the pressure difference across it.
- **Translational dynamics**: forces on a moving bubble (Stokes drag, added mass, pressure-gradient forces), the potential flow around a sphere, and the bubble's transient and harmonic response to the surrounding flow. The immobilised-interface case is the main drag model, with the mobile Hadamard–Rybczynski limit as a comparison.
- A numerical example with order-of-magnitude checks.
- A discussion of the model's limitations. The Basset history force is neglected to obtain an analytical ODE, and the document quantifies this. Vessel walls, bubble deformation and fragmentation, and a full non-Newtonian description of blood are not included.

The project started as a degree assignment and was later extended independently.

## Repository structure

| Path | Content |
|---|---|
| `gas-bubble-dynamics.pdf` | Full document (in Catalan) |
| `src/main.tex` | LaTeX source |
| `src/referencies.bib` | Bibliography (biblatex/Biber) |
| `src/*.png` | Figures |
| `src/genera_figures.py` | Script that regenerates the two figures (Python 3, `numpy`, `matplotlib`) |

## Building the PDF

From `src/`:

```bash
pdflatex main.tex
biber main
pdflatex main.tex
pdflatex main.tex
```

## Author

Cesc Barrera Serra, Engineering Physics student at UPC (Barcelona). The document includes a statement on authorship and the use of AI tools.
