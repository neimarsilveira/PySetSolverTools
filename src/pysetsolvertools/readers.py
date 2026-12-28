import re

import pandas as pd


def read_solution_from_rst(file_name: str):
    # open file
    with open(file_name, "r") as file:
        # read lines as a list
        lines = file.readlines()
        reading_data = False
        data = []
        for line in lines:
            line = line.strip()  # dealing with trailing spaces and newline characters

            # skip comments
            if line.startswith("#"):
                continue

            # skip blank lines
            if line == "":
                continue

            # check with the quantity is solution
            if line == "Analysis::extractQuantity: Solution":
                reading_data = True
                continue

            # skip if this is not solution
            if not reading_data:
                continue

            # read solution
            line_data = re.split(",", line)
            # skip header lines
            if line_data[0] == "pointX":
                continue

            # get point as tuple
            point = tuple(float(value) for value in line_data[:3])

            # get solution values
            solution = [float(value) for value in line_data[3:] if value != ""]

            # group point and solution values in a new data entry
            data.append([point, *solution])

    return pd.DataFrame(data, columns=["point", "u", "v", "w"])


def read_reaction_from_extract(file_name: str):
    with open(file_name, "r") as file:
        lines = file.readlines()
        reading_data = False
        step = 0
        data = []
        for line in lines:
            line = line.strip()
            line_data = re.split(r"[ \(\)]+", line)[1:]  # dropping first column (line number)

            if line_data[0] != "Reaction_force":
                if reading_data:
                    data.append([step, *step_reaction_sum])
                reading_data = False
                step_reaction_sum = None
                continue

            if not reading_data:
                reading_data = True
                step += 1
                step_reaction_sum = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]

            var_index = int(line_data[1])
            step_reaction_sum[var_index] += float(line_data[2])

        # Using for-else statement to handle EOF
        # else:
        # append the last step
        if step_reaction_sum:
            data.append([step, *step_reaction_sum])

    return pd.DataFrame(data, columns=["step", "rx", "ry", "rz", "mx", "my", "mz"])
