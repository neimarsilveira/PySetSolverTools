# PySetSolverTools

A Python package with helpers for reading ISET result files, exporting
load–displacement curves to CSV, and other handy things.

## Installation

Install it straight from GitHub with:

```bash
python -m pip install git+ssh://git@github.com/neimarsilveira/PySetSolverTools.git
```

or, if you want to edit the code, clone it and install it in editable mode:

```bash
git clone git@github.com:neimarsilveira/PySetSolverTools.git
python -m pip install -e PySetSolverTools
```

## Usage

```python
from pysetsolvertools import (
    Simulation,
    Study,
    export_load_disp_curve_as_CSV,
    read_reaction_from_extract,
    read_solution_from_rst,
)

# Pair of points where the displacements were extracted
points = ((222.5, 100.0, 50.0), (227.5, 100.0, 50.0))

study = Study(
    name="My study",
    simulations=[
        # reads results_files/my_simulation.rst and results_files/my_simulation.extract
        Simulation.case("results_files/my_simulation", "My simulation", points),
    ],
)

for sim in study.simulations:
    solution = read_solution_from_rst(sim.disp_file)  # columns: point, u, v, w
    reaction = read_reaction_from_extract(
        sim.load_file
    )  # columns: step, rx, ry, rz, mx, my, mz

    # Relative displacement in x between the two points, one value per step
    pt1, pt2 = sim.points
    u1 = solution[solution["point"] == pt1]["u"].reset_index(drop=True)
    u2 = solution[solution["point"] == pt2]["u"].reset_index(drop=True)
    disp = (u2 - u1).abs()

    load = reaction["ry"].abs() / 1000  # N to kN

    export_load_disp_curve_as_CSV("my_simulation.csv", disp, load)
```

The output has two columns, `disp` and `load`, and starts at (0, 0).

**Note:** the points must match the coordinates in the `.rst` file exactly.
Otherwise, no rows are selected.

To export an experimental range from its lower and upper curves (data frames
with columns `disp` and `load`), use `export_band_as_CSV`. The output has the
columns `disp`, `low` and `high`:

```python
import pandas as pd
from pysetsolvertools import export_band_as_CSV

lower = pd.read_csv("lower.csv")
upper = pd.read_csv("upper.csv")
export_band_as_CSV("band.csv", lower, upper)
```

To draw the same range with Matplotlib (not installed with this package), use
`plot_experimental_data`:

```python
import matplotlib.pyplot as plt
from pysetsolvertools import plot_experimental_data

fig, ax = plt.subplots()
plot_experimental_data(ax, lower, upper)
```
