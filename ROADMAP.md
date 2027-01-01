# 9–12 Month Development Roadmap

The sequence below prioritizes analytical foundations before high-fidelity simulation. Adjust dates around coursework and research commitments.

| Phase | Duration | Main outcome |
|---|---:|---|
| 1. Rocket nozzle CFD | 5–7 weeks | Validated compressible-flow model and geometry study |
| 2. Performance simulator | 4–6 weeks | Python/MATLAB engine-cycle performance calculator |
| 3. Regenerative cooling | 6–8 weeks | Thermal-fluid and structural assessment |
| 4. Turbomachinery | 6–8 weeks | Conceptual pump/impeller CFD and structural study |
| 5. Integrated study | 8–10 weeks | Connected propulsion trade study and technical report |

## Phase 1 — Nozzle CFD
Build a parametric converging-diverging nozzle in SolidWorks. Predict ideal flow properties analytically, then compare Fluent results across mesh levels and operating conditions. Deliver geometry, mesh study, contour plots, centerline profiles, and a concise report.

## Phase 2 — Thermodynamic simulator
Create reusable Python or MATLAB functions for idealized propulsion performance. Include thrust, specific impulse, characteristic velocity, thrust coefficient, and parameter sweeps. Compare selected cases against a trusted thermochemistry/performance reference such as NASA CEA.

## Phase 3 — Cooling and thermal stress
Study a simplified regenerative-cooling passage and chamber/nozzle wall using safe, prescribed thermal boundary conditions. Couple thermal results to a Mechanical stress/deformation assessment. Clearly state material and boundary-condition assumptions.

## Phase 4 — Turbomachinery
Analyze a conceptual centrifugal impeller or pump stage. Start with a simplified, single-phase fluid model; document rotating-frame assumptions, pressure rise, flow behavior, and structural margins.

## Phase 5 — Integrated propulsion study
Combine the performance model, nozzle results, thermal assessment, and structural results into a conceptual trade study. Quantify uncertainty and identify which assumptions most influence predicted performance.

## Suggested calendar
- Months 1–2: nozzle CFD
- Month 3: performance simulator
- Months 4–5: cooling and thermal-structural analysis
- Months 6–7: turbomachinery
- Months 8–10: integrated study
- Months 11–12: polish reports, validate, present, and seek research feedback

## Definition of done
Each project has a clear question, assumptions, governing equations, reproducible setup, validation, mesh/convergence evidence where applicable, sensitivity study, limitations, plots, and a final report. Do not describe planned work as completed experience.
