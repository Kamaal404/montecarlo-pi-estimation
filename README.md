# Monte Carlo π Estimation 🎯

An interactive visualization of estimating π using the Monte Carlo method. Watch as random points converge to approximate the mathematical constant π in real-time!

## Demo

![Streamlit App Demo](screenshots/streamlit_demo.png)
*Interactive Monte Carlo π estimation with real-time animation and convergence analysis*

## What is This?

This project demonstrates how to estimate π using probability and random sampling. By throwing random "darts" at a square and counting how many land inside a circle, we can approximate π with surprising accuracy.

### The Math Behind It

The method exploits a simple geometric relationship:

```
Area of circle    πr²       π
─────────────── = ──── = ───
Area of square    (2r)²     4
```

So if we count random points:
```
π ≈ 4 × (points inside circle / total points)
```

## Features

### Interactive Streamlit App
- **Real-time animation** - Watch points being plotted progressively
- **Adjustable speed** - From very slow (educational) to very fast
- **Live metrics** - See π estimate, error, and accuracy update in real-time
- **Convergence plot** - Visualize how the estimate improves with more points
- **Responsive controls** - Adjust sample size from 100 to 100,000 points

### Basic Python Script
- Simple implementation for learning
- Clean visualization with matplotlib
- Easy to modify and experiment with

## Installation

```bash
# Clone the repository
git clone https://github.com/Kamaal404/montecarlo-pi-estimation.git
cd pi_calculation_MC_simulation

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Run the Interactive Web App

```bash
streamlit run streamlit_app.py
```

Then open your browser at `http://localhost:8501`

**Controls:**
1. Adjust the number of points (100 - 100,000)
2. Enable/disable animation
3. Choose animation speed
4. Toggle convergence plot
5. Click "Run Simulation"

### Run the Basic Script

```bash
python main.py
```

This will generate 10,000 random points and display the result. Modify the `N` variable in `main.py` to change the sample size.

## How It Works

1. **Generate Random Points** - Create N random (x, y) coordinates in a square from (-1, -1) to (1, 1)

2. **Calculate Distance** - For each point, compute the Euclidean distance from the origin:
   ```
   d = √(x² + y²)
   ```

3. **Count Points Inside** - If d ≤ 1, the point falls inside the unit circle

4. **Estimate π** - Apply the formula:
   ```
   π ≈ 4 × (points_inside / total_points)
   ```

5. **Convergence** - As N increases, the estimate converges to the true value of π (3.14159...)

## Why Does This Work?

The Monte Carlo method is based on the **Law of Large Numbers**. As we increase the number of random samples, the ratio of points inside the circle approaches the ratio of the areas.

With enough points:
- The fraction of points inside → π/4
- Multiply by 4 → π

## Example Results

| Points (N) | Estimated π | Error     | Accuracy  |
|------------|-------------|-----------|-----------|
| 100        | ~3.08       | ~0.06     | ~98%      |
| 1,000      | ~3.156      | ~0.014    | ~99.5%    |
| 10,000     | ~3.1436     | ~0.002    | ~99.9%    |
| 100,000    | ~3.14189    | ~0.0003   | ~99.99%   |

*Results vary due to randomness*

## Project Structure

```
pi_calculation_MC_simulation/
│
├── main.py              # Basic Monte Carlo simulation
├── streamlit_app.py     # Interactive web app with animation
├── requirements.txt     # Python dependencies
├── screenshots/         # Demo screenshots
└── README.md           # This file
```

## Dependencies

- **numpy** - Fast array operations and random number generation
- **matplotlib** - Plotting and visualization
- **streamlit** - Interactive web app framework

## Learning Resources

Want to learn more about Monte Carlo methods?

- [Monte Carlo Method - Wikipedia](https://en.wikipedia.org/wiki/Monte_Carlo_method)
- [Estimating Pi Using Monte Carlo - GeeksforGeeks](https://www.geeksforgeeks.org/estimating-value-pi-using-monte-carlo/)
- [Khan Academy - Pi and Circles](https://www.khanacademy.org/math/geometry-home/circles)

## Customization

### Change Sample Size (main.py)
```python
N = 50000  # Change this value
```

### Adjust Animation Speed (streamlit_app.py)
```python
# Modify the speed_map dictionary
speed_map = {
    "Very Slow": (10, 0.1),   # (batch_size, delay_seconds)
    "Custom": (250, 0.005),    # Add your own preset
    ...
}
```

### Change Color Scheme
```python
# In plotting sections
ax.scatter(x[inside], y[inside], color='#your_color')
```

## Contributing

Feel free to open issues or submit pull requests if you have ideas for improvements!

## License

This project is open source and available for educational purposes.

## Author

Created as a demonstration of Monte Carlo simulation methods for estimating mathematical constants.

---

**Try it out and watch mathematics come to life!** 🎲✨
