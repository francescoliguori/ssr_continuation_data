# Data for "Continuation of the collapse state in strength reduction analysis of unsaturated slopes under transient seepage using hybrid virtual elements"

Francesco S. Liguori, Giovanna Capparelli. Dipartimento di Ingegneria Informatica, Modellistica, Elettronica e Sistemistica, Università della Calabria, Rende (CS), Italy. Contact: francesco.liguori@unical.it

This dataset contains the data of the numerical results of the paper. For each application of Section 6 it gives:

- the meshes;
- the nodal pressure heads at each instant, which are the data of the strength reduction;
- the factors of safety by continuation and by restart, with the cost of each.

The folder `7_abaqus` holds the input files of the Abaqus reference analyses and the factors of safety they give. The finite element code is not included. Material parameters, boundary conditions of the flow problems and the effective stress parameter χ of each application are given in the paper, in the section quoted below.

License: CC BY 4.0.

## Units and conventions

- Lengths are in m, forces in kN, stresses in kPa and times in h (computing times in s).
- The pressure head h is in m and is negative in suction. The pore-water pressure is u_w = γ_w h, with γ_w = 9.81 kN/m³.
- `*_nodes.csv`: a header line, then one line per node with x, y (m), fixed_x and fixed_y. fixed_x and fixed_y are 1 where that displacement component is zero (rollers on the sides, fixed base).
- `*_elements.csv`: no header. One line per element, listing its vertices counterclockwise as 1-based row indices of the nodes file. Quadrilaterals have four vertices, polygons four to seven, cut cells four to six.
- `heads_*.csv`: no header. One row per node, in the order of the nodes file, and one column per instant, in the order of the rows of the corresponding `fs_*.csv` file.
- `fs_*.csv`: a header line, then one row per instant. The columns are:
  - the instant;
  - the factor of safety by continuation and by restart;
  - the Newton iterations and computing time of each;
  - `restart`, which would be 1 where the continuation started again from scratch, and is 0 at every instant of these analyses.

  The first row is the initial strength reduction, common to both. Newton iterations include those of rejected arc-length steps and, for the strength reductions from the unloaded state, those of the equilibrium at F = 1. Computing times are wall-clock times of the Julia implementation, run on one thread of a performance core of an Intel Core i9-12900K, one analysis at a time, and are given only for comparison. The times of the continuation are the smallest of four repeated runs at each instant.
- Coordinates and heads are written with 17 significant digits, which reproduce the double-precision values of the analyses exactly.

## Folders

`1_dry_slope`: the dry slope of Griffiths and Lane (Section 6.1).
- `mesh_*`: the six meshes of the first table of Section 6.1, three structured quadrilateral meshes and three barycentric duals of constrained Delaunay triangulations with spacings of 1.8, 1.1 and 0.75 m (`mesh_polygons_h<spacing>`).
- `fs_strength_reduction.csv`: the factors of safety of that table. `control_points_per_element` is the mean number of points per element at which the strength criterion is checked, three per triangle of the centroidal fan on the polygons and one per triangle on the quadrilaterals. The times of the polygonal meshes with spacings 1.8 and 0.75 m come from a single run.
- `fs_unit_weight.csv`: the continuation with respect to the unit weight on the 24×9 mesh. `FS_predicted` is the estimate of the factor of safety of Section 5.3 of the paper, used to choose the transfer step.

`2_griffiths_lu`: the clay and silt slopes of Griffiths and Lu (Section 6.2), each on 48×20 quadrilaterals (`mesh_clay`, `mesh_silt`).
- `heads_<soil>_d.csv`: the steady profiles without flux for the water-table depths below the crest given as d/H in the first column of `fs_<soil>_d_chi_Se.csv` and `fs_<soil>_d_chi_0.csv`. The two files differ in χ: χ = S_e or χ = 0.
- `heads_<soil>_Q.csv`: the steady profiles for the normalised vertical flux Q (negative for infiltration) in the first column of `fs_<soil>_Q_chi_Se.csv`. The depth is fixed at d/H = 1.4 (clay) and 1.1 (silt).
- The heads follow from the closed-form solution of Griffiths and Lu.
- Under evaporation on the silt, where the steady solution does not exist, the head is set to about −1444 m. There the suction stress χs is negligible.

`3_rahardjo`: the slope of Rahardjo et al. (Section 6.3).
- `mesh`: 56×24 quadrilaterals.
- `heads_<I>mmh.csv` and `fs_<I>mmh.csv`: every 6 h up to 240 h, for rainfalls of 9, 36 and 80 mm/h lasting 24 h.
- With 80 mm/h the restart is not computed at 24 and 30 h, where FS < 1, and these entries are NaN.

`4_two_layer`: the two-layer slope on a cut mesh (Section 6.4). The geometry and the rainfalls are those of `3_rahardjo`; a cover of the original soil lies on a stronger and less permeable substrate, separated by a plane interface from z = 28 m at x = 0 to z = 13 m at x = 70 m.
- `mesh_cut1m`: cut grid of 1 m, 1785 elements, of which 150 are cut by the interface or by the face. `mesh_cut1m_layers.csv` gives, one line per element in the order of the elements file, 1 for the cover and 2 for the substrate.
- `heads_<I>mmh.csv` and `fs_<I>mmh.csv`: every 6 h up to 240 h, for rainfalls of 9, 36 and 80 mm/h lasting 24 h. The computing times are not given for this test, and the columns of the times are omitted.
- With 80 mm/h the restart is not computed from 18 to 42 h, where FS < 1, and these entries are NaN. At 48 h the restart from F = 1 does not converge: `FS_restart` is NaN and `iterations_restart` gives the iterations of the failed attempt.
- `fs_80mmh_from_F0.5.csv`: strength reductions from the unloaded state started at F = 0.5 at the instants from 18 to 48 h, which check the continuation below one. These factors of safety were recorded to four decimals.

`5_lu`: the slope of Lu et al. (Section 6.5).
- `mesh_polygons`: 575 polygons.
- `heads.csv` and `fs.csv`: every 5 days up to 113 days, with the time given in h and in d. The criterion is Mohr–Coulomb with three control points per triangle of the centroidal fan. The times are the smallest of four repeated runs at each instant.
- `rainfall.csv`: the daily infiltration applied, which is the record of the reference scaled to 480 mm in total.
- `mesh_quad_60x30` and `fs_dry.csv`: the factors of safety of the dry slope. `control_points_per_fan_triangle` is the number of points per triangle of the centroidal fan at which the strength criterion is checked; a quadrilateral counts as four triangles.

`6_huang_jia`: the earth dam of Huang and Jia (Section 6.6).
- `mesh_polygons`: 877 polygons.
- `heads_steady_before_drawdown.csv`: the steady state before the drawdown. `fs_before_drawdown.csv` gives the factor of safety of this state for χ = 0, 0.483 and 1, together with the dry dam.
- `heads_after_drawdown.csv`: the heads at the 25 instants between 1 and 1500 h after the drawdown. They are shared by `fs_chi_0.csv` and `fs_chi_1.csv`.

`7_abaqus`: the strength reduction with Abaqus/Standard 2020 on the same pore pressures, used as an independent reference (Section 6).

- **File names.** The 61 input files are named `<history>_t<index>_L<level>.inp`.
  - `<history>` is one of: `dry`, `glu_<soil>_d_Se`, `glu_<soil>_d_none`, `glu_<soil>_Q`, `rahardjo_<I>`, `lu`, `huangjia_<χ>`. These correspond to the `fs_*` files above; `glu_<soil>_d_none` is χ = 0.
  - `<index>` is the 0-based row of the instant in that file.
  - Level 1 divides each element of the present mesh into quadrilaterals once, by joining a centre to the midpoints of its edges; level 2 does it twice.
- **What the inputs contain.**
  - The elements are CPE8RP and CPE6MP.
  - The pore pressures are prescribed at the pressure nodes.
  - The strength is that of the Drucker–Prager cone matched to Mohr–Coulomb in plane strain. It is reduced through field variable 1 as F = F0 + (FM − F0)·τ, where τ is the step time of step `SSR`; F0 and FM are written in the heading line.
- `fs_abaqus.csv`: for each input file, the factor of safety, taken as F at the last converged increment.
- `odb_umax.py`: writes the largest nodal displacement at each frame of step `SSR`. Run it with `abaqus python odb_umax.py <job>`.
