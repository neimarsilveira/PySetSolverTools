import numpy as np
import pandas as pd


def band_from_curves(lower: pd.DataFrame, upper: pd.DataFrame) -> pd.DataFrame:
    """Columns disp, low, high, using the points of both curves so no peak or valley is missed."""
    disp = np.union1d(lower["disp"], upper["disp"])
    band = {"disp": disp}
    for name, curve in (("low", lower), ("high", upper)):
        curve = curve.sort_values("disp")  # required by np.interp
        band[name] = np.interp(disp, curve["disp"], curve["load"])
    return pd.DataFrame(band)
