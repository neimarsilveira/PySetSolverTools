"""
This is a helper class for plotting many results for a given simulation.
You pass high-level information, and it takes care of boring work.
How to use it:
    CMOD_points = ((222.5, 100.0, 50.0), (227.5, 100.0, 50.0))
    PropCriteria = Study(
        name="Propagation criteria",
        simulations=[
            Simulation.case("results_files/merr_nuismer", r"MERRNuismer", CMOD_points),
            Simulation.case("results_files/merr_hussain", r"MERRHussain", CMOD_points),
            Simulation.case("results_files/schollmann", r"Schollmann (failed)", CMOD_points),
            Simulation.case("results_files/schollmann2", r"Schollmann2", CMOD_points),
        ],
    )

    for simulation in PropCriteria.simulations:
        ...
"""

from dataclasses import dataclass, field

Point = tuple[float, float, float]


@dataclass(frozen=True)
class Simulation:
    label: str
    disp_file: str
    load_file: str
    points: tuple[Point, Point]

    @classmethod
    def case(cls, path: str, label: str, points: tuple[Point, Point]) -> "Simulation":
        return cls(label=label, disp_file=f"{path}.rst", load_file=f"{path}.extract", points=points)


@dataclass(frozen=True)
class Study:
    name: str
    simulations: list[Simulation] = field(default_factory=list)
