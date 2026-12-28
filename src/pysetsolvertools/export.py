import pandas as pd


def export_load_disp_curve_as_CSV(path, disp, load):
    df = pd.DataFrame({"disp": [0, *disp], "load": [0, *load]})
    return df.to_csv(path, index=False)
