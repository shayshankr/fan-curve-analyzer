import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import fsolve
import io

st.set_page_config(layout="wide", page_title="Fan Curve Analyzer")

st.title("Fan Curve & System Curve Analysis")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Fan Curve Parameters (Top to Bottom)")
    st.write("Fan curve descends from top-left to bottom-right")

    fc_max_pressure = st.number_input("Maximum Pressure (at 0 flow)", value=300.0, min_value=0.0)
    fc_max_flow = st.number_input("Maximum Flow Rate (at 0 pressure)", value=2000.0, min_value=0.0)
    fc_curvature = st.number_input("Curvature (0-1, higher = more curved)", value=0.5, min_value=0.0, max_value=1.0)

    # Fan curve equation: P = P_max * (1 - (Q/Q_max)^n)
    def fan_formula(x):
        if fc_max_flow == 0:
            return 0
        ratio = x / fc_max_flow
        if ratio > 1:
            ratio = 1
        n = 1 + fc_curvature * 2  # Convert 0-1 to 1-3
        return max(0, fc_max_pressure * (1 - ratio**n))

with col2:
    st.subheader("System Curve Parameters")

    sc_static_pressure = st.number_input("Static Pressure (Pa)", value=50.0, min_value=0.0)
    sc_friction = st.number_input("Friction Coefficient", value=0.001, min_value=0.0, step=0.0001, format="%.5f")

    # System curve equation: P = P_static + friction * Q^2
    def system_formula(x):
        return sc_static_pressure + sc_friction * (x ** 2)

# Selection Range
st.subheader("Selection Range")
sr_col1, sr_col2, sr_col3, sr_col4 = st.columns(4)
with sr_col1:
    sr_min_flow = st.number_input("Min Flow Rate (CFM)", value=500.0, min_value=0.0)
with sr_col2:
    sr_max_flow = st.number_input("Max Flow Rate (CFM)", value=1500.0, min_value=0.0)
with sr_col3:
    sr_min_pressure = st.number_input("Min Pressure (Pa)", value=100.0, min_value=0.0)
with sr_col4:
    sr_max_pressure = st.number_input("Max Pressure (Pa)", value=600.0, min_value=0.0)

# Graph size control
st.subheader("Graph Size")
size_col1, size_col2 = st.columns(2)
with size_col1:
    graph_width = st.slider("Width (inches)", min_value=6, max_value=16, value=12, step=1)
with size_col2:
    graph_height = st.slider("Height (inches)", min_value=4, max_value=12, value=7, step=1)

# Generate curves
max_flow_display = max(fc_max_flow * 1.2, 2000)
flow_rates = np.linspace(0, max_flow_display, 500)

fan_pressures = np.array([fan_formula(x) for x in flow_rates])
system_pressures = np.array([system_formula(x) for x in flow_rates])

# Find point of operation (intersection)
def intersection(x):
    return fan_formula(x) - system_formula(x)

operating_point_flow = None
operating_point_pressure = None

try:
    # Search in reasonable range
    for initial_guess in [max_flow_display/4, max_flow_display/2, max_flow_display*0.75]:
        result = fsolve(intersection, initial_guess)
        if result[0] > 0 and abs(intersection(result[0])) < 1:
            operating_point_flow = result[0]
            operating_point_pressure = fan_formula(operating_point_flow)
            break
except:
    pass

# Plot
fig, ax = plt.subplots(figsize=(graph_width, graph_height))
fig.patch.set_facecolor('white')
ax.set_facecolor('white')

# Draw selection range as shaded area
ax.axvspan(sr_min_flow, sr_max_flow, alpha=0.15, color='green', label='Selection Range (Flow)')
ax.axhspan(sr_min_pressure, sr_max_pressure, alpha=0.15, color='yellow', label='Selection Range (Pressure)')

ax.plot(flow_rates, fan_pressures, 'b-', linewidth=3, label='Fan Curve')
ax.plot(flow_rates, system_pressures, 'b--', linewidth=2.5, label='System Curve')

if operating_point_flow is not None and operating_point_flow > 0:
    ax.plot(operating_point_flow, operating_point_pressure, 'ro', markersize=12, label='Point of Operation', zorder=5)
    ax.axvline(operating_point_flow, color='gray', linestyle=':', alpha=0.5, linewidth=1.5)
    ax.axhline(operating_point_pressure, color='gray', linestyle=':', alpha=0.5, linewidth=1.5)
    ax.text(operating_point_flow, operating_point_pressure + 20, f'Operating Point', ha='center', fontsize=10, color='red')

ax.set_xlabel('Volume Flow Rate (CFM)', fontsize=13, color='navy', fontweight='bold')
ax.set_ylabel('Static Pressure (Pa)', fontsize=13, color='navy', fontweight='bold')
ax.set_title('Fan Curve Analysis', fontsize=15, color='navy', fontweight='bold')
ax.grid(True, alpha=0.3, linestyle='-', linewidth=0.5)
ax.legend(fontsize=12, loc='upper right', framealpha=0.95)
ax.set_xlim(0, max_flow_display)
ax.set_ylim(0, 1500)

# Add spines for better appearance
for spine in ax.spines.values():
    spine.set_edgecolor('navy')
    spine.set_linewidth(1.5)

st.pyplot(fig, use_container_width=True)

# Download button
col_dl1, col_dl2, col_dl3 = st.columns([1, 1, 2])

with col_dl1:
    # Save to PNG
    buf_png = io.BytesIO()
    fig.savefig(buf_png, format='png', dpi=300, bbox_inches='tight', facecolor='white')
    buf_png.seek(0)
    st.download_button(
        label="📥 Download PNG",
        data=buf_png,
        file_name="fan_curve.png",
        mime="image/png"
    )

with col_dl2:
    # Save to PDF
    buf_pdf = io.BytesIO()
    fig.savefig(buf_pdf, format='pdf', dpi=300, bbox_inches='tight', facecolor='white')
    buf_pdf.seek(0)
    st.download_button(
        label="📥 Download PDF",
        data=buf_pdf,
        file_name="fan_curve.pdf",
        mime="application/pdf"
    )

# Display operating point
if operating_point_flow is not None and operating_point_flow > 0:
    st.subheader("Operating Point Results")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Volume Flow Rate (CFM)", f"{operating_point_flow:.2f}")
    with col2:
        st.metric("Static Pressure (Pa)", f"{operating_point_pressure:.2f}")
    with col3:
        efficiency = (operating_point_flow / fc_max_flow) * 100
        st.metric("Operating Efficiency (%)", f"{efficiency:.1f}")

    # Check if operating point is in selection range
    st.subheader("Selection Range Status")
    in_flow_range = sr_min_flow <= operating_point_flow <= sr_max_flow
    in_pressure_range = sr_min_pressure <= operating_point_pressure <= sr_max_pressure
    in_both_ranges = in_flow_range and in_pressure_range

    col_status1, col_status2, col_status3 = st.columns(3)

    with col_status1:
        flow_status = "✅ In Range" if in_flow_range else "❌ Out of Range"
        st.write(f"**Flow Rate:** {flow_status}")
        st.write(f"Range: {sr_min_flow:.0f} - {sr_max_flow:.0f} CFM")

    with col_status2:
        pressure_status = "✅ In Range" if in_pressure_range else "❌ Out of Range"
        st.write(f"**Pressure:** {pressure_status}")
        st.write(f"Range: {sr_min_pressure:.0f} - {sr_max_pressure:.0f} Pa")

    with col_status3:
        if in_both_ranges:
            st.success("✅ Operating Point is in Selection Range!")
        else:
            st.error("❌ Operating Point is OUTSIDE Selection Range")
else:
    st.warning("⚠️ No intersection found. Adjust parameters to find operating point.")
