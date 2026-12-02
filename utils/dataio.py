import os

import csv

from datetime import datetime

import json

import numpy as np

import pandas as pd # added to hanlde data operation, PIP required for pandas //05OCT YZ

from pathlib import Path 

timestamp = datetime.now().strftime("%y-%m-%d %H-%M")

# ==========================================================
# Sweep data
# ==========================================================

def save_sweep(
    data,
    folder="Data",
    prefix="sweep"
):
    """
    Save a frequency sweep.

    Parameters
    ----------
    data : dict
        Sweep data dictionary.

    folder : str
        Destination folder.

    prefix : str
        Prefix for the filename.

    Returns
    -------
    str
        Full path of the saved file.
    """

    # Create folder if necessary

    os.makedirs(
        folder,
        exist_ok=True
    )

    # Timestamp

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    filename = (
        f"{prefix}_{timestamp}.npz"
    )

    filepath = os.path.join(
        folder,
        filename
    )

    # Save

    np.savez(
        filepath,
        **data
    )

    print()
    print("Sweep saved:")
    print(filepath)
    print()

    return filepath


# ==========================================================
# Load sweep
# ==========================================================

def load_sweep(filepath):
    """
    Load one sweep.

    Parameters
    ----------
    filepath : str

    Returns
    -------
    dict
    """

    archive = np.load(filepath)

    data = {}

    for key in archive.files:

        data[key] = archive[key]

    return data


# ==========================================================
# Save measurement
# ==========================================================

def save_measurement(
    measurement,
    filepath
):
    """
    Save one interactive measurement.

    Parameters
    ----------
    measurement : dict

    filepath : str
    """

    np.save(
        filepath,
        measurement,
        allow_pickle=True
    )


# ==========================================================
# Load measurement
# ==========================================================


def load_measurement(filepath):

    measurement = np.load(
        filepath,
        allow_pickle=True
    )

    return measurement.item()


# input path for load experiment, begins //14AUG YZ
def load_measurement_pathinput():
    while True:
        filepath = input(
            "enter the filepath of a measurement, q to quit: "
        ).strip()

        if filepath.lower() == "q":
            print("quit")
            return None

        try:
            measurement = load_measurement(filepath)

            print(f"loading successful: {filepath}")
            return measurement

        except FileNotFoundError:
            print(f"cannot find file: {filepath}")
            print("reenter the filepath, q to quit")

        except Exception as e:
            print(f"cannot be loaded: {e}")
            print("reenter the filepath, q to quit") 
# input path for load experiment, ends //14AUG YZ


# ==========================================================
# Load complete experiment
# ==========================================================

def load_experiment(folder):
    """
    Load every measurement contained
    in one experiment folder.

    Parameters
    ----------
    folder : str

    Returns
    -------
    list
        List of measurement dictionaries.
    """

    measurements = []

    files = sorted(
        os.listdir(folder)
    )

    for filename in files:

        if not filename.endswith(".npy"):
            continue

        filepath = os.path.join(
            folder,
            filename
        )

        measurement = load_measurement(
            filepath
        )

        measurements.append(
            measurement
        )

    print()
    print(
        f"Loaded {len(measurements)} measurements."
    )
    print()

    return measurements


# ==========================================================
# List experiment folders
# ==========================================================

def list_experiments(
    base_folder="Data"
):
    """
    List all experiment folders.

    Parameters
    ----------
    base_folder : str

    Returns
    -------
    list
    """

    if not os.path.exists(
        base_folder
    ):

        return []

    folders = []

    for name in sorted(
        os.listdir(base_folder)
    ):

        path = os.path.join(
            base_folder,
            name
        )

        if os.path.isdir(path):

            folders.append(path)

    return folders


# ==========================================================
# Save sweep into experiment folder
# ==========================================================

def save_sweep_to_folder(
    data,
    folder,
    filename="sweep.npz"
):
    """
    Save the sweep inside an experiment folder.

    Parameters
    ----------
    data : dict

    folder : str

    filename : str
    """

    filepath = os.path.join(
        folder,
        filename
    )

    np.savez(
        filepath,
        **data
    )

    print()

    print("Sweep saved:")

    print(filepath)

    print()

    return filepath


# ==========================================================
# Save resonance fit
# ==========================================================
def save_fit(
    fit,
    folder,
    filename="fit.json"
):
    """
    Save resonance fit result.
    Converts numpy objects into normal Python
    types before writing JSON.
    """
    os.makedirs(
        folder,
        exist_ok=True
    )

    filepath = os.path.join(
        folder,
        filename
    )

    # Convert numpy objects

    clean_fit = {}

    for key, value in fit.items():

        if isinstance(
            value,
            np.ndarray
        ):

            clean_fit[key] = value.tolist()


        elif isinstance(
            value,
            np.floating
        ):

            clean_fit[key] = float(value)
        elif isinstance(
            value,
            np.integer
        ):

            clean_fit[key] = int(value)
        else:

            clean_fit[key] = value



    with open(
        filepath,
        "w"
    ) as file:

        json.dump(
            clean_fit,
            file,
            indent=4
        )


    print()

    print(
        "Fit saved:"
    )

    print(
        filepath
    )

    return filepath

def save_summary(
    summary,
    folder,
    filename#="summary.csv", # changed from filename = "summary.csv" to allow setting the filename by input from external calling function //11OCT YZ
):
    filepath = os.path.join(
        folder,
        filename
    )

    keys = list(
        summary.keys()
    )

    rows = zip(
        *[
            summary[key]
            for key in keys
        ]
    )
    with open(
        filepath,
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow(
            keys
        )

        writer.writerows(
            rows
        )

    print("Summary saved: ", filepath, " - ", timestamp)
    print()

    return filepath
    
def cal_files_loader(dest_folder):
    folder = Path(dest_folder)
    cal_files = [
        f for f in folder.glob("*.npy")
        if "calibration" not in f.name.lower()
    ]
    # cal_files = list(
    #     folder.glob("*.npy") # all files with .npy extension in the folder will be loaded //14OCT YZ
    # )
    print(cal_files) # show target file path and name //05OCT YZ

    return cal_files

def npy_converter(npy_file): # convert npy file to csv file //05OCT YZ
    raw_npy = np.load(npy_file, allow_pickle=True).item()
    
    for key in raw_npy.keys():
             
        print(key, type(raw_npy[key]), np.shape(raw_npy[key]))

    npy_con =  pd.DataFrame({
        "time": raw_npy["time"],
        "x_0": raw_npy["x_0"],
        "y_0": raw_npy["y_0"],
        "r_0": raw_npy["r_0"],
        "phase_0": raw_npy["phase_0"],
        "x_1": raw_npy["x_1"],
        "y_1": raw_npy["y_1"],
        "r_1": raw_npy["r_1"],
        "phase_1": raw_npy["phase_1"],
    })

    npytime = raw_npy["metadata"]["timestamp"][:19]


    npy_con.insert(0, "timestamp", npytime)


    print(npy_con)

    output_csv = npy_file.with_name(npy_file.stem + "_csv.csv")
    npy_con.to_csv(output_csv, index=False) #//skip saving action //09OCT YZ

    return npy_con # add the return to support other functions //08OCT YZ

def LH_sum_files_loader(dest_folder):
    folder = Path(dest_folder)
    LH_sum_files = [
        f for f in folder.glob("*LH_summary.csv")
       
    ]
   
    print(LH_sum_files) 
    
    LH_sum_data_list = []

    for file in LH_sum_files:

        df = pd.read_csv(file)

        LH_sum_data = {
            "angles": df["angle"].to_numpy(),
            "created": df["created"].iloc[0],
            "x_0": df["x_0"].to_numpy(),
            "y_0": df["y_0"].to_numpy(),
            "x_1": df["x_1"].to_numpy(),
            "y_1": df["y_1"].to_numpy()
        }

        LH_sum_data_list.append(LH_sum_data)
    return LH_sum_data_list

def npzloader(dest_folder):
   import numpy as np
from pathlib import Path


def npzloader(dest_folder):

    dest_folder = Path(dest_folder)

    npz_files = list(dest_folder.glob("*.npz"))

    if len(npz_files) != 1:
        raise ValueError(
            f"Expected exactly one NPZ file, found {len(npz_files)}."
        )

    npz_file = npz_files[0]

    # read file timestamp
    npz_timestamp = datetime.fromtimestamp(npz_file.stat().st_mtime).strftime("%Y-%m-%d %H:%M:%S")
    with np.load(npz_files[0]) as data:

        frequency = data["frequency"].copy()

        x_0 = data["x_0"].copy()
        y_0 = data["y_0"].copy()

        x_1 = data["x_1"].copy()
        y_1 = data["y_1"].copy()
    
    
    # read amplitudes
    amplitude_0 = np.hypot(x_0, y_0)
    amplitude_1 = np.hypot(x_1, y_1)

    return frequency, amplitude_0, amplitude_1, npz_timestamp
