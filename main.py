"""
Author(s): Paul Chung
Last Update: Mar 18, 2025
"""

from multiprocessing import Event

import matplotlib.pyplot as plt
import MEAutility as MEA
import numpy as np
import pandas as pd
import scipy as sp
import yaml
from matplotlib.artist import get


def raster():
    sampling_rate = input("Enter the sampling rate: ")

    tdata = np.load(
        "20260130m1slice2/spike_times.npy"
    )  # insert time-file path here `input("Enter the file name (exactly\): ")`
    event_data = np.load(
        "20260130m1slice2/spike_clusters.npy"
    )  # insert event-file path here `input("Enter the file name (exactly\): ")`

    indices = np.argsort(event_data)
    adj_tdata = tdata[indices] / sampling_rate
    adj_event_data = event_data[indices]

    unique_clusters, split_indices = np.unique(adj_event_data, return_index=True)

    spikes_by_cluster = np.split(adj_tdata, split_indices[1:])

    xzoom = input("Enter the xzoom factor: ")
    yzoom = input("Enter the yzoom factor: ")

    plt.eventplot(
        spikes_by_cluster,
        orientation="horizontal",
        lineoffsets=unique_clusters,
        colors="black",
    )
    plt.xlim(0, xzoom)
    plt.ylim(0, yzoom)
    plt.xlabel("Time (s)")
    plt.ylabel("Event ID")
    plt.title("Raster Plot of Events")
    plt.show()

    # configuring data (config your data)
    ipt = input(
        "What format do you want to save the data in (audio-video, video, audio, image, gif)?"
    )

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
    # config ends here
