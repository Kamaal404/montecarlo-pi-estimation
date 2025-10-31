import numpy as np
import matplotlib.pyplot as plt
import streamlit as st
import time

st.set_page_config(page_title="Monte Carlo π Estimation", page_icon="🎯", layout="wide")

st.title("🎯 Monte Carlo π Estimation")
st.markdown("""
This interactive simulation estimates π using the Monte Carlo method by randomly
generating points and checking how many fall inside a circle.
""")

# Show the formula
st.subheader("📐 Mathematical Formula")
st.latex(r"\pi \approx 4 \times \frac{\text{Points inside circle}}{\text{Total points}}")
st.markdown("""
**How it works**: We generate random points in a square from (-1, -1) to (1, 1).
Points with distance ≤ 1 from origin fall inside the unit circle.
Since the area ratio is π/4, we multiply by 4 to get π.
""")

st.divider()

# Controls
st.sidebar.header("⚙️ Simulation Parameters")
N = st.sidebar.slider(
    "Number of Random Points",
    min_value=100,
    max_value=100000,
    value=10000,
    step=100,
    help="More points = better accuracy"
)

st.sidebar.divider()
st.sidebar.header("🎬 Animation Settings")
enable_animation = st.sidebar.checkbox("Enable Animation", value=True)

if enable_animation:
    animation_speed = st.sidebar.select_slider(
        "Animation Speed",
        options=["Very Slow", "Slow", "Medium", "Fast", "Very Fast"],
        value="Fast"
    )

    # Speed settings: (points per batch, delay in seconds)
    speed_map = {
        "Very Slow": (10, 0.1),
        "Slow": (50, 0.05),
        "Medium": (100, 0.02),
        "Fast": (200, 0.01),
        "Very Fast": (500, 0.001)
    }
    batch_size, delay = speed_map[animation_speed]
else:
    batch_size = N
    delay = 0

st.sidebar.divider()
show_convergence = st.sidebar.checkbox("Show Convergence Plot", value=True)
convergence_steps = st.sidebar.slider(
    "Convergence Plot Steps",
    min_value=5,
    max_value=50,
    value=20
)

if st.sidebar.button("🎲 Run Simulation", type="primary"):
    st.session_state.run_simulation = True

if 'run_simulation' not in st.session_state:
    st.session_state.run_simulation = False

# Main simulation
if st.session_state.run_simulation:
    # Generate all points upfront
    np.random.seed()
    x_all = np.random.uniform(-1, 1, N)
    y_all = np.random.uniform(-1, 1, N)

    # Calculate distance from origin: d = sqrt(x^2 + y^2)
    dist_all = np.sqrt(x_all**2 + y_all**2)
    inside_all = dist_all <= 1  # Points inside unit circle

    # Setup display areas
    col1, col2, col3, col4 = st.columns(4)
    metric1 = col1.empty()
    metric2 = col2.empty()
    metric3 = col3.empty()
    metric4 = col4.empty()

    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("🔵 Point Distribution")
        plot_placeholder = st.empty()

    with col_right:
        if show_convergence:
            st.subheader("📈 Real-Time Convergence")
            convergence_placeholder = st.empty()
        else:
            st.info("Enable convergence plot in sidebar")

    # Animation loop
    if enable_animation:
        conv_points = []
        conv_estimates = []
        num_batches = int(np.ceil(N / batch_size))

        for batch_idx in range(num_batches):
            start_idx = batch_idx * batch_size
            end_idx = min((batch_idx + 1) * batch_size, N)
            current_n = end_idx

            # Slice data to current batch
            x = x_all[:current_n]
            y = y_all[:current_n]
            inside = inside_all[:current_n]

            # Formula: π ≈ 4 * (points_inside / total_points)
            # This works because circle_area/square_area = πr²/(2r)² = π/4
            pi_estimate = 4 * np.sum(inside) / current_n
            pi_error = abs(pi_estimate - np.pi)
            accuracy = (1 - pi_error / np.pi) * 100

            # Update metrics
            metric1.metric("Estimated π", f"{pi_estimate:.6f}")
            metric2.metric("Actual π", f"{np.pi:.6f}")
            metric3.metric("Error", f"{pi_error:.6f}")
            metric4.metric("Accuracy", f"{accuracy:.2f}%")

            # Scatter plot
            fig1, ax1 = plt.subplots(figsize=(8, 8))
            ax1.scatter(x[inside], y[inside], color='#1f77b4', s=1, label='Inside', alpha=0.6)
            ax1.scatter(x[~inside], y[~inside], color='#ff7f0e', s=1, label='Outside', alpha=0.6)

            # Draw circle and square boundaries
            circle = plt.Circle((0, 0), 1, color='black', fill=False, linewidth=2)
            ax1.add_artist(circle)
            ax1.plot([-1, 1, 1, -1, -1], [-1, -1, 1, 1, -1], 'k--', linewidth=1, alpha=0.5)

            ax1.set_xlim(-1.1, 1.1)
            ax1.set_ylim(-1.1, 1.1)
            ax1.set_xlabel("x", fontsize=12)
            ax1.set_ylabel("y", fontsize=12)
            ax1.set_title(f"N = {current_n:,} / {N:,} points\nInside: {np.sum(inside):,} | Outside: {np.sum(~inside):,}",
                         fontsize=14, fontweight='bold')
            ax1.legend(loc='upper right', fontsize=10)
            ax1.set_aspect('equal')
            ax1.grid(True, alpha=0.3)

            plot_placeholder.pyplot(fig1)
            plt.close()

            # Convergence plot
            if show_convergence:
                conv_points.append(current_n)
                conv_estimates.append(pi_estimate)

                fig2, ax2 = plt.subplots(figsize=(8, 8))
                ax2.plot(conv_points, conv_estimates, 'o-', color='#2ca02c',
                        linewidth=2, markersize=4, label='π Estimate')
                ax2.axhline(y=np.pi, color='red', linestyle='--',
                           linewidth=2, label=f'True π = {np.pi:.6f}')
                ax2.fill_between([min(conv_points), max(conv_points)], np.pi - 0.05, np.pi + 0.05,
                               alpha=0.2, color='red', label='±0.05 error')

                ax2.set_xscale('log')
                ax2.set_xlabel("Number of Points (log scale)", fontsize=12)
                ax2.set_ylabel("Estimated π", fontsize=12)
                ax2.set_title("Convergence to π", fontsize=14, fontweight='bold')
                ax2.legend(loc='best', fontsize=10)
                ax2.grid(True, alpha=0.3, which='both')
                ax2.set_ylim(2.5, 4.0)

                convergence_placeholder.pyplot(fig2)
                plt.close()

            if delay > 0:
                time.sleep(delay)

    else:
        # No animation - show everything at once
        x = x_all
        y = y_all
        inside = inside_all

        # Same formula as above
        pi_estimate = 4 * np.sum(inside) / N
        pi_error = abs(pi_estimate - np.pi)
        accuracy = (1 - pi_error / np.pi) * 100

        metric1.metric("Estimated π", f"{pi_estimate:.6f}")
        metric2.metric("Actual π", f"{np.pi:.6f}")
        metric3.metric("Error", f"{pi_error:.6f}")
        metric4.metric("Accuracy", f"{accuracy:.2f}%")

        # Scatter plot
        fig1, ax1 = plt.subplots(figsize=(8, 8))
        ax1.scatter(x[inside], y[inside], color='#1f77b4', s=1, label='Inside', alpha=0.6)
        ax1.scatter(x[~inside], y[~inside], color='#ff7f0e', s=1, label='Outside', alpha=0.6)

        circle = plt.Circle((0, 0), 1, color='black', fill=False, linewidth=2)
        ax1.add_artist(circle)
        ax1.plot([-1, 1, 1, -1, -1], [-1, -1, 1, 1, -1], 'k--', linewidth=1, alpha=0.5)

        ax1.set_xlim(-1.1, 1.1)
        ax1.set_ylim(-1.1, 1.1)
        ax1.set_xlabel("x", fontsize=12)
        ax1.set_ylabel("y", fontsize=12)
        ax1.set_title(f"N = {N:,} points\nInside: {np.sum(inside):,} | Outside: {np.sum(~inside):,}",
                     fontsize=14, fontweight='bold')
        ax1.legend(loc='upper right', fontsize=10)
        ax1.set_aspect('equal')
        ax1.grid(True, alpha=0.3)

        plot_placeholder.pyplot(fig1)
        plt.close()

        # Convergence analysis
        if show_convergence:
            with st.spinner("Calculating convergence..."):
                sample_sizes = np.logspace(2, np.log10(N), convergence_steps, dtype=int)
                sample_sizes = np.unique(sample_sizes)
                pi_estimates = []

                for n in sample_sizes:
                    x_temp = np.random.uniform(-1, 1, n)
                    y_temp = np.random.uniform(-1, 1, n)
                    dist_temp = np.sqrt(x_temp**2 + y_temp**2)
                    inside_temp = dist_temp <= 1
                    pi_est = 4 * np.sum(inside_temp) / n
                    pi_estimates.append(pi_est)

            fig2, ax2 = plt.subplots(figsize=(8, 8))
            ax2.plot(sample_sizes, pi_estimates, 'o-', color='#2ca02c',
                    linewidth=2, markersize=6, label='π Estimate')
            ax2.axhline(y=np.pi, color='red', linestyle='--',
                       linewidth=2, label=f'True π = {np.pi:.6f}')
            ax2.fill_between(sample_sizes, np.pi - 0.05, np.pi + 0.05,
                           alpha=0.2, color='red', label='±0.05 error')

            ax2.set_xscale('log')
            ax2.set_xlabel("Number of Points (log scale)", fontsize=12)
            ax2.set_ylabel("Estimated π", fontsize=12)
            ax2.set_title("Convergence to π", fontsize=14, fontweight='bold')
            ax2.legend(loc='best', fontsize=10)
            ax2.grid(True, alpha=0.3, which='both')

            convergence_placeholder.pyplot(fig2)
            plt.close()

    st.divider()

    with st.expander("ℹ️ How It Works"):
        st.markdown("""
        ### Monte Carlo Method for π Estimation

        1. **Generate Random Points**: Create N random (x, y) coordinates in a 2×2 square

        2. **Check Distance**: Calculate Euclidean distance from origin: $d = \\sqrt{x^2 + y^2}$

        3. **Count Inside Circle**: If $d \\leq 1$, point is inside the unit circle

        4. **Estimate π**: Use the formula:
        $$\\pi \\approx 4 \\times \\frac{\\text{Points inside}}{\\text{Total points}}$$

        This works because the area of a circle is πr² and the square is (2r)², so the ratio is π/4.
        """)
else:
    st.info("👈 Set parameters and click 'Run Simulation' to start!")

    st.markdown("""
    ### What you'll see:
    - **Animated Point Plotting**: Watch points appear progressively
    - **Real-Time Metrics**: π estimate, error, and accuracy updates
    - **Point Distribution**: Blue dots inside circle, orange dots outside
    - **Convergence Plot**: How the estimate improves with more points
    - **Speed Controls**: Adjust animation from very slow to very fast
    """)

st.divider()
st.markdown("""
<div style='text-align: center; color: gray; padding: 20px;'>
    <p>Monte Carlo Simulation for π Estimation</p>
</div>
""", unsafe_allow_html=True)
