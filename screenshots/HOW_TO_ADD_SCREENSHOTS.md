# How to Add Screenshots

Follow these steps to capture and add screenshots to your README:

## Step 1: Run the Streamlit App

```bash
streamlit run streamlit_app.py
```

## Step 2: Take Screenshots

### Screenshot 1: Full Streamlit App (`streamlit_demo.png`)
1. Wait for the app to load in your browser
2. Set parameters (e.g., 10,000 points, enable animation)
3. Click "Run Simulation" and let it complete
4. Take a full window screenshot showing:
   - The sidebar with controls
   - The metrics at the top
   - Both plots (point distribution and convergence)
5. Save as: `screenshots/streamlit_demo.png`

**Windows shortcut**: Windows + Shift + S (Snipping Tool)

### Screenshot 2: Point Distribution (`point_distribution.png`)
1. After running a simulation
2. Take a close-up screenshot of just the left plot (Point Distribution)
3. Make sure it shows the blue and orange points clearly
4. Save as: `screenshots/point_distribution.png`

### Screenshot 3: Convergence Plot (`convergence_plot.png`)
1. After running a simulation
2. Take a close-up screenshot of just the right plot (Convergence Analysis)
3. Make sure the convergence curve is visible
4. Save as: `screenshots/convergence_plot.png`

## Step 3: Verify Screenshots

After saving all three screenshots:
1. Check that files exist in the `screenshots/` folder
2. Make sure they're named exactly as shown above
3. The README will automatically display them

## Alternative: Use Windows Snipping Tool

1. Press `Windows + Shift + S`
2. Select area to capture
3. Paste into Paint or any image editor
4. Save with the correct filename in the `screenshots/` folder

## Tips for Good Screenshots

- Use a high resolution (at least 1920x1080)
- Make sure text is readable
- Capture with good color contrast
- For the full app screenshot, resize the browser window to show everything nicely
- Run the simulation with around 10,000-20,000 points for a good balance

## Need Help?

If the images don't show up in the README on GitHub:
1. Make sure the screenshots are in the `screenshots/` folder
2. Check that filenames match exactly (case-sensitive)
3. Push the screenshots to GitHub along with your code
