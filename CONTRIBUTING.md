# Working on this portfolio

Keep work reproducible and technically reviewable.

## Suggested workflow
1. Create a project branch or a focused commit.
2. Record the engineering question, assumptions, units, and source references.
3. Keep input files and scripts separate from generated solver output.
4. Add analytical checks before trusting numerical results.
5. Record solver version, mesh details, boundary conditions, convergence criteria, and residual/monitor history.
6. Include limitations and uncertainty in every report.

## File conventions
Use descriptive filenames, SI units by default, and versioned geometry/input files. Avoid committing large solver databases, licensed software files, or proprietary data.

## Review checklist
- Are units consistent?
- Are boundary conditions physically justified?
- Is there evidence of mesh independence?
- Are mass, momentum, and energy balances checked where relevant?
- Are results compared with an analytical or trusted reference?
- Are plots labeled with units and operating conditions?
