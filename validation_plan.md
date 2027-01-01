# Validation plan

| Stage | Check | Evidence to save |
|---|---|---|
| Input data | Units, density and elastic constants | Source log and CSV |
| Geometry | 100 × 100 × 10 mm, four layers | Dimensioned geometry |
| Boundary conditions | Fixed-end definition | Model screenshot and notes |
| Mesh | Mesh refinement study | Frequency / response convergence table |
| Modal | Natural frequencies and mode shapes | CSV and original plots |
| Harmonic | Frequency response under 100 N load | Response curves and solver settings |
| Acoustic | Coupling and acoustic boundary conditions | Model notes and pressure plots |
| Cross-validation | Analytical vs Python vs ANSYS | Comparison table and error calculation |

A result is considered validated only after inputs, assumptions, units and numerical convergence have been documented.
