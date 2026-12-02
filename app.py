
import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Intelligent Temperature Control",
    page_icon="🌡️",
    layout="wide"
)

st.title("🌡️ Intelligent Fuzzy Logic-Based Temperature Control")
st.write(
    "An interactive simulation comparing conventional ON/OFF "
    "control with a fuzzy-style temperature controller."
)

st.sidebar.header("Simulation Settings")

target = st.sidebar.slider("Target Temperature (°C)", 20, 100, 60)
initial = st.sidebar.slider("Initial Temperature (°C)", 0, 100, 30)
steps = st.sidebar.slider("Simulation Steps", 20, 200, 100)


def fuzzy_control(error):
    centers = [-30, -10, 0, 10, 30]
    widths = [20, 10, 5, 10, 20]
    outputs = [-100, -60, 0, 60, 100]

    error = np.clip(error, -30, 30)
    degrees = []

    for center, width in zip(centers, widths):
        membership = max(0, 1 - abs(error - center) / width)
        degrees.append(membership)

    total = sum(degrees)

    if total == 0:
        return 0

    return sum(
        degree * output
        for degree, output in zip(degrees, outputs)
    ) / total


def simulate(controller):
    temperature = float(initial)
    history = [temperature]
    controls = []

    for _ in range(steps):
        error = target - temperature

        if controller == "Fuzzy":
            control = fuzzy_control(error)
        else:
            if error > 1:
                control = 100
            elif error < -1:
                control = -100
            else:
                control = 0

        temperature += 0.02 * control
        history.append(temperature)
        controls.append(control)

    return history, controls


if st.button("▶ Run Temperature Simulation", type="primary"):

    fuzzy_temp, fuzzy_outputs = simulate("Fuzzy")
    conventional_temp, conventional_outputs = simulate("ON/OFF")

    fuzzy_error = abs(target - fuzzy_temp[-1])
    conventional_error = abs(target - conventional_temp[-1])

    st.subheader("Simulation Results")

    col1, col2, col3 = st.columns(3)

    col1.metric("Target Temperature", f"{target} °C")
    col2.metric("Fuzzy Final Temperature", f"{fuzzy_temp[-1]:.2f} °C")
    col3.metric("Fuzzy Final Error", f"{fuzzy_error:.2f} °C")

    st.write("### Controller Comparison")

    comparison = pd.DataFrame({
        "Controller": ["Conventional ON/OFF", "Fuzzy-style"],
        "Final Temperature (°C)": [
            conventional_temp[-1], fuzzy_temp[-1]
        ],
        "Final Error (°C)": [
            conventional_error, fuzzy_error
        ]
    })

    st.dataframe(comparison, use_container_width=True)

    st.write("### Temperature Response Graph")

    fig, ax = plt.subplots(figsize=(10, 5))

    ax.plot(conventional_temp, label="Conventional ON/OFF")
    ax.plot(fuzzy_temp, label="Fuzzy-style Controller")
    ax.axhline(target, linestyle="--", label="Target Temperature")

    ax.set_xlabel("Simulation Steps")
    ax.set_ylabel("Temperature (°C)")
    ax.set_title("Temperature Control Performance")
    ax.legend()
    ax.grid(True)

    st.pyplot(fig)
    plt.close(fig)

    st.write("### Fuzzy Controller Output")

    fig2, ax2 = plt.subplots(figsize=(10, 4))
    ax2.plot(fuzzy_outputs)
    ax2.set_xlabel("Simulation Steps")
    ax2.set_ylabel("Control Output")
    ax2.set_title("Fuzzy-style Controller Output")
    ax2.grid(True)

    st.pyplot(fig2)
    plt.close(fig2)

    if fuzzy_error < 1:
        st.success("Simulation completed successfully!")
    else:
        st.info("Simulation completed. Try changing the temperature settings.")

st.divider()

st.subheader("How the System Works")

st.write("""
1. User selects the target temperature.
2. The system calculates the temperature error.
3. The fuzzy-style controller evaluates membership values.
4. A weighted control output is calculated.
5. The simulation updates the temperature.
6. Results are compared with conventional ON/OFF control.
""")

st.caption(
    "Academic simulation using a simplified mathematical model. "
    "This is not a physical industrial controller."
)
