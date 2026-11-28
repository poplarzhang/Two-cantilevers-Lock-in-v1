
import numpy as np
import matplotlib.pyplot as plt

def response_sim():
    # Angle: 0° to 360°, step 5°
    theta_deg = np.arange(0, 361, 5)
    theta_rad = np.deg2rad(theta_deg)

    kappa = 0.02

    # First response: C_D1
    CD1 = np.abs(np.cos(theta_rad))
    CD1[np.isclose(np.cos(theta_rad), 0.0, atol=1e-12)] = kappa

    # Second response: C_D2
    cos_90_minus_theta = np.cos(np.deg2rad(90 - theta_deg))
    CD2 = np.abs(cos_90_minus_theta)
    CD2[np.isclose(cos_90_minus_theta, 0.0, atol=1e-12)] = kappa

    # Plot
    fig, ax1 = plt.subplots(figsize=(10, 5.5))
    ax2 = ax1.twinx()

    # C_D1: blue, left y-axis
    ax1.plot(
        theta_deg, CD1,
        color='blue', marker='o',
        markersize=3.5, linewidth=1.8,
        label=r'$C_{D1}$'
    )

    # C_D2: red, right y-axis
    ax2.plot(
        theta_deg, CD2,
        color='red', marker='s',
        markersize=3.5, linewidth=1.8,
        label=r'$C_{D2}$'
    )

    # Axis settings
    ax1.set_xlim(0, 360)
    ax1.set_ylim(0, 1.05)
    ax2.set_ylim(0, 1.05)

    ax1.set_xticks(np.arange(0, 361, 30))

    ax1.set_xlabel(r'Angle $\theta$ (degrees)')
    ax1.set_ylabel(r'$C_{D1}$', color='blue')
    ax2.set_ylabel(r'$C_{D2}$', color='red')

    ax1.tick_params(axis='y', labelcolor='blue')
    ax2.tick_params(axis='y', labelcolor='red')

    ax1.grid(True, alpha=0.3)

    fig.tight_layout()
    plt.show()
