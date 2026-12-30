import pandas as pd

from pysetsolvertools.processing import band_from_curves


def export_load_disp_curve_as_CSV(path, disp, load):
    df = pd.DataFrame({"disp": [0, *disp], "load": [0, *load]})
    return df.to_csv(path, index=False)


def export_band_as_CSV(path, lower: pd.DataFrame, upper: pd.DataFrame):
    return band_from_curves(lower, upper).to_csv(path, index=False)
