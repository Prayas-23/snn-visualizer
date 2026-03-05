import streamlit as st
from snn_model import simulate_snn, plot_results

st.title("Spiking Neural Network Visualizer")

st.write("Simple simulator of a spiking neuron")

threshold = st.slider("Neuron Threshold",0.5,2.0,1.0)
current = st.slider("Input Current",0.1,1.5,0.6)

if st.button("Run Simulation"):

    potentials, spikes = simulate_snn(
        time_steps=200,
        threshold=threshold,
        input_current=current
    )

    fig = plot_results(potentials,spikes)

    st.pyplot(fig)