# Validation and Verification Principles

## Verification: did the model solve the equations correctly?
- Check units and limiting cases.
- Test analytical functions with known solutions.
- Inspect mesh quality and perform systematic refinement.
- Track residuals and engineering monitors.
- Check conservation of mass and energy where applicable.
- Document solver settings and numerical schemes.

## Validation: are the equations and assumptions suitable?
- Compare against analytical solutions in simplified regimes.
- Compare against trusted published/reference data when available.
- State model-form limitations, material assumptions, and boundary-condition uncertainty.
- Avoid claiming validation beyond the conditions actually checked.

## Reporting
Every plot needs axis labels, units, legend, and operating conditions. Every reported number should be traceable to an input, equation, or simulation result.
