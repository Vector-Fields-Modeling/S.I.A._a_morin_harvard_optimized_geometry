# Morin Optimized Geometry Electrode — Electric Field Simulation

This component implements the algorithmic definition and computational modeling of the electric field for the **Morin variational electrode geometry** under high vacuum conditions. It evaluates field distribution, boundary conditions, and geometric relaxation properties compared to standard spherical geometries.

## 📊 Visual Output

The script renders a comprehensive layout composed of two analytical views:
* **Real Electrode Geometry (1:1:1 Scale):** An interactive 3D surface mesh tracking the exact coordinate envelope $\(X, Y, Z\)$ defined by the variational bounds, anchoring its focus at the focal point $\(P\)$.
* **Field Concentration and Spherical Deviation:** A 2D contour mapping plane $\(Z=0\)$ evaluating the normalized logarithmic electric field strength, $\ln(E)$. It evaluates boundary layer effects, cross-sectional constraints ($0.85d$ horizontal / $1.06d$ vertical), and superimposes a dashed geometric reference sphere to map edge optimization.


## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:** Computes the transverse profile boundary via $\(r_{\text{transverse}} = \sqrt{a^{4/3} \cdot x^{2/3} - x^2}\)$ and processes field matrix expansion over an arbitrary multi-point discrete observation grid.
* **Core Dependecies:** `numpy`, `matplotlib` (with `mpl_toolkits.mplot3d` extension).
* **Execution Paradigm:** Employs the `TkAgg` interactive framework loop to sustain real-time viewport manipulation and structural rotations.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
   ```bash
   pip install numpy matplotlib
   ```
2. Run the computational script:
   ```bash
   python morin_harvard_optimized_geometry.py
   ```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):**
*https://zenodo.org/search?q=creators.orcid%3A%220009-0006-5044-9430%22&l=list&p=1&s=10&sort=bestmatch*
*https://doi.org/10.5281/zenodo.25537218*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
