# Methodology

## 1. Research baseline

The source chapter studies a four-layer, 100 mm × 100 mm × 10 mm composite plate. It describes modal, harmonic and acoustic analyses in ANSYS Workbench and states that finite-element results were checked against analytical results.

## 2. Geometry and boundary conditions

- Plate dimensions: 100 mm × 100 mm × 10 mm.
- Layer count: four.
- Modal analysis: one end fixed.
- Harmonic analysis: fixed support and 100 N force on the top face.

The exact layer sequence, layer thicknesses, material orientations and harmonic frequency sweep must be transcribed and checked against the complete paper before claiming exact reproduction.

## 3. Material data

The repository includes only density values visible in the available source extract. Density alone is insufficient for a structural composite model. Obtain and verify the full elastic constants, Poisson ratios, shear moduli, orthotropic constants, orientations and damping data before solving.

Do not fill missing properties with guessed values. If an illustrative assumption is introduced, label it clearly and run sensitivity analysis.

## 4. Analysis stages

### Modal
Calculate natural frequencies and mode shapes. Compare only models with matching boundary conditions, material data and layer construction.

### Harmonic
Apply the documented 100 N load. Record the frequency sweep, load direction, response quantity and damping assumptions.

### Acoustic
Document the acoustic fluid domain, structural-acoustic coupling, radiation or enclosure boundary conditions, and pressure observation locations. A structural natural frequency alone does not uniquely determine room acoustic pressure.

## 5. Validation

Use analytical benchmarks where their assumptions apply. Perform mesh convergence and compare Python and ANSYS outputs under equivalent modelling assumptions. Record relative error and explain discrepancies.
