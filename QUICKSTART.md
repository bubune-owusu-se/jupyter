# Quick Start Guide

## Installation

1. **Navigate to the project directory**:
   ```bash
   cd /mnt/c/Users/bubun/CascadeProjects/arduino-jupyter
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **(Optional) Test the data loader**:
   ```bash
   python test_data_loader.py
   ```
   This will verify that all utilities work correctly with your sample data.

4. **Launch Jupyter Notebook**:
   ```bash
   jupyter notebook
   ```

5. **Open `thermal_viewer.ipynb`** in your browser

## First Run

1. Click **Cell → Run All** to execute all cells
2. Enter your data directory path:
   ```
   /mnt/c/Users/bubun/CascadeProjects/Thermal-Monitoring/thermal_data/raw_data
   ```
3. Click **"Load Directory"**
4. Start exploring your thermal data!

## Navigation Tips

### Consecutive Mode (Default)
- Use **◀ Previous** and **Next ▶** buttons to scroll through frames
- Each frame is compared with the next sequential frame
- Great for seeing changes over time

### Arbitrary Mode
1. Click the mode toggle to switch to **"Arbitrary"**
2. Use the two dropdown menus to select any frames
3. Perfect for comparing specific time periods

### Colorscale Sync
- **Unchecked**: Each frame shows its own temperature range (better contrast)
- **Checked**: Both frames use the same scale (easier absolute comparison)

## Sample Workflow

```
1. Load your data directory
2. Browse through consecutive frames to get an overview
3. Notice an interesting temperature change?
4. Switch to Arbitrary mode
5. Select those specific frames to analyze in detail
6. Toggle colorscale sync to see absolute vs. relative changes
7. Check the statistics panel for quantitative analysis
```

## Features at a Glance

| Feature | Description |
|---------|-------------|
| **Three-Panel Layout** | Two heatmaps + delta visualization |
| **Consecutive Mode** | Sequential frame navigation |
| **Arbitrary Mode** | Pick any two frames |
| **Sync Toggle** | Independent or synchronized color scales |
| **Statistics** | Min, max, mean, std dev for each frame |
| **Interactive Plots** | Zoom, pan, hover with Plotly |
| **Timestamps** | Extracted from filename and displayed |

## Troubleshooting

### Import errors
```bash
pip install -r requirements.txt
```

### Widgets not showing
```bash
jupyter nbextension enable --py widgetsnbextension
```

### Need to restart kernel
In Jupyter: **Kernel → Restart & Run All**

## Your Data Format

The viewer expects D6T-32L-01A sensor CSV files:
- **Format**: Row, Column, Temperature
- **Size**: 1024 rows (32x32 grid)
- **File naming**: `thermal_YYYYMMDD_HHMMSS_raw.csv`

## Next Steps

- Explore your existing thermal data
- Compare frames from different sessions
- Analyze temperature deltas
- Use statistics to identify anomalies

Enjoy exploring your thermal data! 🌡️
