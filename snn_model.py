import numpy as np
import matplotlib.pyplot as plt

def simulate_snn(time_steps=200, threshold=1.0, input_current=0.6, decay=0.95):

    membrane = 0
    spikes = []
    potentials = []

    for t in range(time_steps):

        membrane = membrane * decay + input_current

        if membrane >= threshold:
            spikes.append(1)
            membrane = 0
        else:
            spikes.append(0)

        potentials.append(membrane)

    return potentials, spikes


def plot_results(potentials, spikes):

    fig, ax = plt.subplots(2,1, figsize=(8,6))

    ax[0].plot(potentials)
    ax[0].set_title("Membrane Potential")

    spike_times = [i for i,v in enumerate(spikes) if v==1]
    ax[1].eventplot(spike_times)
    ax[1].set_title("Spike Train")

    return fig