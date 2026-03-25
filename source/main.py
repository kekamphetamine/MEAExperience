"""
Author(s): Paul Chung
Last Updated: Mar 25, 2025
"""

import os
import pprint
from multiprocessing import Event

import matplotlib.pyplot as plt
import MEAutility as mea
import numpy as np
import pandas as pd
import scipy as sp
import yaml
from matplotlib.artist import get


def raster():
    sampling_rate = float(input("Enter the sampling rate: "))

    tdata = np.load(
        "20260130m1slice2/spike_times.npy"
    )  # insert time-file path here `input("Enter the file name (exactly\): ")`
    event_data = np.load(
        "20260130m1slice2/spike_clusters.npy"
    )  # insert event-file path here `input("Enter the file name (exactly\): ")`
    tdata_sec = tdata / sampling_rate
    indices = np.argsort(event_data)
    adj_tdata = tdata_sec[indices]
    adj_event_data = event_data[indices]

    unique_clusters, split_indices = np.unique(adj_event_data, return_index=True)

    spikes_by_cluster = np.split(adj_tdata, split_indices[1:])

    x_u_zoom = float(input("Enter the x-upperbound factor (in seconds): "))
    x_l_zoom = float(input("Enter the x-lowerbound factor (in seconds): "))
    y_u_zoom = float(input("Enter the y-upperbound factor (cluster ID): "))
    y_l_zoom = float(input("Enter the y-lowerbound factor (cluster ID): "))

    plt.eventplot(
        spikes_by_cluster,
        orientation="horizontal",
        lineoffsets=unique_clusters,
        colors="black",
    )
    plt.xlim(x_l_zoom, x_u_zoom)
    plt.ylim(y_l_zoom, y_u_zoom)
    plt.xlabel("Time (s)")
    plt.ylabel("Cluster ID")
    plt.title("Raster Plot of Events")
    plt.show()
    # configuring data (config your data)
    #


def configure_data(ipt):
    """
    Configure the data format to save in the config.yaml file.
    Returns the input format.
    """
    with open("config.yaml", "r") as file:
        config = yaml.safe_load(file)

    if ipt == "audio-video":
        config["output_settings"]["target_format"] = "audio-video"
    elif ipt == "video":
        config["output_settings"]["target_format"] = "video"
    elif ipt == "audio":
        config["output_settings"]["target_format"] = "audio"
    elif ipt == "image":
        config["output_settings"]["target_format"] = "image"
    elif ipt == "gif":
        config["output_settings"]["target_format"] = "gif"
    else:
        print("Invalid input")

    print(config)
    with open("config.yaml", "w") as file:
        yaml.dump(config, file)
    return ipt
    # config ends here


raster()

ipt = input(
    "What format do you want to save the data in (audio-video, video, audio, image, gif)?"
).lower()
configure_data(ipt)

# assuming 120 electrodes, in micrometers
user_mea = {
    "dim": [6, 8, 10, 12, 12, 12, 12, 12, 12, 10, 8, 6],
    "electrode_name": "user",
    "description": "a brief description of the probe",
    "pitch": 200,
    "shape": "circle",
    "size": 7.5,
    "sortlist": None,
    "stagger": [
        600,  # 1200-600
        400,
        200,
        0,
        0,
        0,
        0,
        0,
        0,
        200,  # 1200-1000
        400,
        600,
    ],
    "type": "mea",
}

with open("user.yaml", "w") as f:
    yaml.dump(user_mea, f)

yaml_files = [f for f in os.listdir(".") if f.endswith(".yaml")]
print(yaml_files)

mea.add_mea("user.yaml")
mea120 = mea.return_mea("user")
plt.plot(mea120.positions[:, 1], mea120.positions[:, 2], "b*")
_ = plt.axis("equal")
