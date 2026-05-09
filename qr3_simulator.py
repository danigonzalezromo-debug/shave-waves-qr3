import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("Interactive Shear Wave Simulator")

A = st.slider("Amplitude", 0.1, 5.0, 1.0)
w = st.slider("Angular Frequency", 0.1, 10.0, 2.0)
phi = st.slider("Phase", 0.0, 6.28, 0.0)
B = st.slider("Vertical Shift", -2.0, 2.0, 0.0)

x = np.linspace(0, 10, 1000)
y = A * np.sin(w * x + phi) + B

fig, ax = plt.subplots()
ax.plot(x, y)
ax.set_title("Modulated Acoustic Signal")
ax.set_xlabel("Time")
ax.set_ylabel("Amplitude")

st.pyplot(fig)