# 01 — Supersonic Rocket Nozzle CFD

## Objective
Characterize idealized compressible flow through a converging-diverging nozzle and quantify how geometry and operating assumptions affect the exit flow.

## Tools
SolidWorks for parametric geometry; ANSYS Fluent for compressible CFD; Python/MATLAB for analytical comparisons and plotting.

## Workflow
1. Define a 2D axisymmetric baseline geometry and document dimensions/assumptions.
2. Calculate isentropic reference values using the analytical utilities in `src/propulsion/`.
3. Create at least three systematically refined meshes.
4. Set appropriate compressible-flow models and clearly documented boundary conditions.
5. Monitor mass flow, exit pressure, and representative flow quantities.
6. Compare CFD against ideal relations and explain discrepancies.
7. Perform a small geometry or pressure-ratio sensitivity study.

## Deliverables
- Parametric CAD and solver setup notes
- Mesh-independence table
- Mach, pressure, temperature, and velocity contours
- Centerline and exit-plane profiles
- Validation and limitations report

## Acceptance checks
Mass conservation, stable convergence, mesh sensitivity quantified, and analytical comparisons with units. Do not report solver convergence alone as proof of physical validity.
