Download rayleigh.py.txt and reproduce.py.txt and rename them rayleigh.py and reproduce.py. Place input_profiles.csv, mean_profiles.csv and local_columns.csv in a results subdirectory beside those scripts. Run: python reproduce.py. Requires NumPy and SciPy. The script checks all 336 default eigenproblems against the archived results.

Rayleigh diagnostic on saved wave-current profiles, 7 December 2026

Reproduction: python reproduce.py
Requires Python >=3.8, NumPy and SciPy (tested with SciPy 1.5).
The script runs analytic/independent solver checks and recomputes the 120
mean-profile and 216 local-column default Rayleigh solutions from the public
input_profiles.csv. It compares phase speeds and displacement-shape measures
with the archived CSV tables. No access to Unity or private simulation files is
required. Plotting additionally requires Matplotlib: python plot_results.py.

rayleigh.py implements an exact transfer solution for each piecewise-linear
shear layer, plus an independent conservative ODE form and a standard-Rayleigh
boundary value check. No new ocean or wave dynamics are integrated.

Default interpolation: piecewise linear through the vertical centers, flat
endpoint half-cells. Profiles are quasi-Eulerian mean velocity, not the
prognostic Lagrangian mean velocity. Local samples use horizontally centered
native face velocities at nine regularly spaced columns. Only the 8 cm carrier
travelling along +x is physically populated; other azimuths and no-wave cases
are hypothetical probe waves.

The correction being measured is the LINEAR shear-induced frequency/depth
structure correction. The saved finite-amplitude self-interaction is kept
separate; this diagnostic does not solve the finite-amplitude rotational wave
problem or test conservation of the complete coupling.

The original four-case Unity campaign stopped near 11.7 s with FAILED status.
All four cases have complete selected snapshots at 0,2,4,6,8,10 s. The failure
cause was not established from the available logs. None was restarted for
this diagnostic. The requested 30 s campaign remains incomplete.

Fields and normalization are documented in the gallery and summary.json.
No-wave rows are probes, not previously present waves. Surface-normalized
vertical displacement q and vertical velocity w are compared independently
against the finite-depth no-shear sinh mode; shape percentages are relative
L2 norms integrated over depth. Depth profiles plot only the upper 3 cm.

Source equations: Ellingsen & Li 2017, doi:10.1002/2017JC012994;
Li & Ellingsen 2019, doi:10.1029/2018JC014390.
