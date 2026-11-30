
import numpy as np
import matplotlib.pyplot as plt

def response_sim():
    # Angle: 0° to 360°, step 5°
    theta_deg = np.arange(0, 361, 5)
    theta_rad = np.deg2rad(theta_deg)

    kappa = 0.02

    #responses: VD1, VD2
    VD1 = np.abs(np.cos(theta_rad))
    VD1[np.isclose(np.cos(theta_rad), 0.0, atol=1e-12)] = kappa

    cos_90_minus_theta = np.cos(np.deg2rad(90 - theta_deg))
    VD2 = np.abs(cos_90_minus_theta)
    VD2[np.isclose(cos_90_minus_theta, 0.0, atol=1e-12)] = (kappa-0.01)

    # Plot
    fig, ax1 = plt.subplots(figsize=(10, 5.5))
    ax2 = ax1.twinx()

    # cantilever 1 blue, cantilever 2 red
    ax1.plot(
        theta_deg, VD1,
        color='blue', marker='o',
        markersize=3.5, linewidth=1.8,
        label=r'$V_{D1}$',
    )

    # C_D2: red, right y-axis
    ax2.plot(
        theta_deg, VD2,
        color='red', marker='s',
        markersize=3.5, linewidth=1.8,
        label=r'$V_{D2}$',
    )

    # Axis 
    ax1.set_xlim(0, 360)
    ax1.set_ylim(0, 1.05)
    ax2.set_ylim(0, 1.05)

    ax1.set_xticks(np.arange(0, 361, 90)) # tick space = 90

   
    ax1.set_xlabel(r'Azimuth Angle $\theta$ (°)', fontsize = 18)
    ax1.set_ylabel(r'$V_{D1}$', color='blue',fontsize = 18)
    ax2.set_ylabel(r'$V_{D2}$', color='red', fontsize = 18)
    # set axis label and size
    ax1.tick_params(axis='x', labelsize = 18)
    ax1.tick_params(axis='y', labelcolor='blue', labelsize = 18)
    ax2.tick_params(axis='y', labelcolor='red', labelsize = 18)

    ax1.grid(True, alpha=0.3)

    fig.suptitle(
                f"Simulation of AMP Evolution by Azimuth",
                fontsize = 18
    )
    
    fig.tight_layout()

    plt.show()

def ITD_sim(speed, distance):
    
    c=speed #sound speed
    l=distance #distance between cantilevers

    theta = np.arange(0, 360, 5)

    itd = (l / c) * np.cos(np.deg2rad(45 + theta)) *1000000 #itd in microsecond
  
    # Plot
    fig, ax = plt.subplots(figsize=(8, 5))

    ax.plot(theta, itd, marker='o', markersize=3)

    ax.set_xlabel(r"Azimuth angle $\theta$ (°)", fontsize=12)
    ax.set_ylabel(r"ITD ($\mu$s)", fontsize=12)
    ax.set_title("Simulation of ITD by Azimuth", fontsize=14)

    ax.set_xlim(0, 355)
    ax.set_xticks(np.arange(0, 360, 45))

    ax.grid(True, linestyle='--', alpha=0.5)

    plt.tight_layout()
    plt.show()

def plot_comps2time_mV(csvtemp, cal_file): # plot the components of the calibration file // 08OCT YZ
    # csvtemp is temporary csv data, cal_file is the calibration file //08OCT YZ

    plt.figure(figsize=(10, 6))

    counts = len(csvtemp["x_0"])
    final_time = csvtemp["time"].iloc[-1]

    npytime= csvtemp["timestamp"].iloc[0]
    
    plt.plot(csvtemp["time"], csvtemp["x_0"]*1000, label="x_0") #all ploted in mV, raw data is in V
    plt.plot(csvtemp["time"], csvtemp["y_0"]*1000, label="y_0")
    plt.plot(csvtemp["time"], csvtemp["x_1"]*1000, label="x_1")
    plt.plot(csvtemp["time"], csvtemp["y_1"]*1000, label="y_1")


    plt.title(f"{cal_file.stem}\n{npytime}\ncounts = {counts}--final {final_time}", fontsize = 16)

    plt.xlabel("Time", fontsize = 16)

    ax = plt.gca()
    ax.xaxis.get_offset_text().set_fontsize(18)

    plt.ylabel("Amplitude (mV)", fontsize = 18)
    #optimize the range of Y axis into 6 segments
    #y_min = min(np.min(csvtemp["x_0"]),np.min(csvtemp["y_0"]),np.min(csvtemp["x_1"]),np.min(csvtemp["y_1"])) * 1000*1.05
    y_abs_max = max(np.max(np.abs(csvtemp["x_0"])), np.max(np.abs(csvtemp["y_0"])),
                    np.max(np.abs(csvtemp["x_1"])),np.max(np.abs(csvtemp["y_1"]))) * 1000*1.05    
    y_ticks = np.linspace(-y_abs_max, y_abs_max, 7)
    plt.ylim(-y_abs_max, y_abs_max)

    plt.yticks(y_ticks, fontsize=18)
    plt.tick_params(axis="both", labelsize=18)
    
    plt.legend(fontsize = 18)
    plt.grid(True)
    plt.tight_layout()

    output_plot = cal_file.with_name(
        cal_file.stem + "_comps2time.png"
    )
    
    plt.savefig(output_plot, dpi=300)

    # plt.show()
    plt.close()

    print(f"Plot saved: {output_plot}")


def plot_comps2time_V(csvtemp, cal_file): # plot the components of the calibration file // 08OCT YZ
    # csvtemp is temporary csv data, cal_file is the calibration file //08OCT YZ

    plt.figure(figsize=(10, 6))

    counts = len(csvtemp["x_0"])
    final_time = csvtemp["time"].iloc[-1]

    npytime= csvtemp["timestamp"].iloc[0]
    
    plt.plot(csvtemp["time"], csvtemp["x_0"], label="x_0") #all ploted in mV, raw data is in V
    plt.plot(csvtemp["time"], csvtemp["y_0"], label="y_0")
    plt.plot(csvtemp["time"], csvtemp["x_1"], label="x_1")
    plt.plot(csvtemp["time"], csvtemp["y_1"], label="y_1")


    plt.title(f"{cal_file.stem}\n{npytime}\ncounts = {counts}\nfinal {final_time}", fontsize = 14)

    plt.xlabel("Time", fontsize = 14)

    ax = plt.gca()
    ax.xaxis.get_offset_text().set_fontsize(14)

    plt.ylabel("Amplitude (V)", fontsize = 14)
    #optimize the range of Y axis into 3 segments
    y_min = min(np.min(csvtemp["x_0"]),np.min(csvtemp["y_0"]),np.min(csvtemp["x_1"]),np.min(csvtemp["y_1"]))
    y_max = max(np.max(csvtemp["x_0"]),np.max(csvtemp["y_0"]),np.max(csvtemp["x_1"]),np.max(csvtemp["y_1"]))
    y_ticks = np.linspace(y_min, y_max, 7)
    plt.ylim(y_min, y_max)

    plt.yticks(y_ticks, fontsize=14)
    plt.tick_params(axis="both", labelsize=14)
    
    plt.legend(fontsize = 14)
    plt.grid(True)
    plt.tight_layout()

    output_plot = cal_file.with_name(
        cal_file.stem + "_comps2time_V.png"
    )
    
    plt.savefig(output_plot, dpi=300)

    # plt.show()
    plt.close()

    print(f"Plot saved: {output_plot}")


def plot_directivity(
        calibration,
        save_path=None
):
    fig, ax = plt.subplots(
        figsize=(7, 7),
        subplot_kw={"projection": "polar"}
    )

    # read calibration 
    angles_cal = np.asarray(calibration["angles"])

    calib_timestamp = (
        calibration["created"][5:16].replace("T", " - ")
    )

    # Construct complex responses
    Z0 = (
        np.asarray(calibration["x_0"])
        + 1j * np.asarray(calibration["y_0"])
    )

    Z1 = (
        np.asarray(calibration["x_1"])
        + 1j * np.asarray(calibration["y_1"])
    )

    # calculate magnitudes and normalize 
    mag0 = np.abs(Z0)
    mag1 = np.abs(Z1)
    mag0 = mag0/np.nanmax(mag0)
    mag1 = mag1/np.nanmax(mag1)

    # degrees in radians
    theta = np.deg2rad(angles_cal)

    # Sort data according to angles
    sort_idx = np.argsort(angles_cal)

    theta = theta[sort_idx]
    mag0 = mag0[sort_idx]
    mag1 = mag1[sort_idx]

    angles_sorted = angles_cal[sort_idx]

    # Close the curves for a full 360-degree sweep
    if (
        len(theta) > 1
        and np.isclose(angles_sorted[0], 0)
        and np.isclose(angles_sorted[-1], 355)
    ):
        theta = np.append(theta, theta[0] + 2 * np.pi)
        mag0 = np.append(mag0, mag0[0])
        mag1 = np.append(mag1, mag1[0])

    # plot cantilevers
    ax.plot(
        theta,
        mag0,
        color="blue",
        linewidth=1.2,
        marker="o",
        markersize=3,
        label=r"Cantilever 1"
    )

    ax.plot(
        theta,
        mag1,
        color="red",
        linewidth=1.2,
        marker="o",
        markersize=3,
        label=r"Cantilever 2"
    )

    # coordinate config
    ax.set_theta_zero_location("N")
    ax.set_theta_direction(-1)

    ax.set_thetagrids(
        np.arange(0, 360, 30),
        fontsize=16 # fontsize enlarged YZ
    )

    ax.set_ylim(0, 1)

    ax.set_yticks([0.25, 0.50, 0.75, 1.00])

    ax.set_yticklabels(
        ["0.25", "0.50","0.75", "1.00"],
        fontsize=14
    )

    ax.set_rlabel_position(225)

    # tile and legen
    ax.set_title(
        f"Polar Directivity - ({calib_timestamp})",
        pad=22,
        fontsize = 16
    )

    ax.grid(alpha=1) # transparency control, 0 = fully transparent, 1 = none transparent
    
    ax.legend(
        loc="upper right",
        bbox_to_anchor=(1.25, 1.12),
        fontsize=16
    )

    plt.tight_layout()

    # Save figure
    if save_path is not None:
        plt.savefig(
            save_path,
            dpi=300,
            bbox_inches="tight"
        )

    plt.show()
    plt.close()

    print("Directivity plot completed and saved.")
    print("Cantilever 1 |Z0| range:",
          np.nanmin(mag0), np.nanmax(mag0))
    print("Cantilever 2 |Z1| range:",
          np.nanmin(mag1), np.nanmax(mag1))
    print("=-=-=-=-=-=")
